"""Validate the Day 22 hand-in before doing any scoring."""

from __future__ import annotations

import csv
import re
from pathlib import Path
from xml.etree.ElementTree import ParseError

from defusedxml.common import DefusedXmlException

from oms_lab.normalize import load_manifest_by_name, normalize_xml
from oms_lab.qc import check_boxes, check_poses


PACK_MANIFEST = "qc/pack_manifest.jsonl"
SUBMISSION_CONTRACT_VERSION = 2
QC_FORM = "qc/qc_form.csv"
AFTER_OMS = "exports/after/oms.xml"
AFTER_POSE = "exports/after/pose.xml"
EXPORTS = (AFTER_OMS, AFTER_POSE, "exports/before/oms.xml", "exports/before/pose.xml")
REQUIRED_FILES = (*EXPORTS, PACK_MANIFEST, QC_FORM, "qc/review_log.csv", "TEAM.md", "report/team/group_report.md")
INDIVIDUAL_REPORT = re.compile(r"report/team/[A-Za-z0-9]+_[A-Za-z0-9]+(?:_[A-Za-z0-9]+)*\.md")


def is_individual_report(path: str) -> bool:
    templates = {"report/team/mssv_hoten.md", "report/team/group_report.md"}
    return path.casefold() not in templates and INDIVIDUAL_REPORT.fullmatch(path) is not None


def _check_reports(root: Path) -> None:
    team = (root / "TEAM.md").read_text(encoding="utf-8-sig")
    section = team.partition("## Thành viên")[2].split("\n## ", 1)[0]
    roster = []
    for line in section.splitlines():
        columns = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(columns) == 4 and columns[0].isdigit() and columns[2]:
            if not columns[1] or not columns[3]:
                raise ValueError(f"TEAM.md: member {columns[2]} needs a name and assigned work")
            roster.append(columns[2].casefold())
    if len(roster) not in {4, 5} or len(roster) != len(set(roster)):
        raise ValueError("TEAM.md: list 4 or 5 members with distinct MSSVs in the Thành viên table")
    reports = [
        path for path in (root / "report/team").glob("*.md")
        if is_individual_report(path.relative_to(root).as_posix())
    ]
    ids = {path.stem.split("_", 1)[0].casefold() for path in reports}
    if ids != set(roster) or len(ids) != len(reports):
        raise ValueError("report/team: submit exactly one individual report for each MSSV in TEAM.md")
    for path in reports:
        if not path.read_text(encoding="utf-8-sig").strip():
            raise ValueError(f"empty individual report: {path.name}")


def _check_qc_form(path: Path) -> None:
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream, strict=True))
    except csv.Error as exc:
        raise ValueError(f"{QC_FORM}: {exc}") from exc
    if len(rows) != 8 or {row.get("item") for row in rows} != set(map(str, range(1, 9))):
        raise ValueError(f"{QC_FORM}: fill all 8 QC items exactly once")
    for row in rows:
        answer = (row.get("answer") or "").strip().casefold()
        if answer not in {"yes", "no", "n/a"} or not all(
            (row.get(key) or "").strip() for key in ("evidence", "reviewer")
        ):
            raise ValueError(f"{QC_FORM}: item {row['item']} needs yes/no/N/A, evidence and reviewer")


def _load_export(root: Path, name: str, manifest: dict, *, pose: bool) -> dict:
    try:
        payload = normalize_xml(root / name, manifest)
    except (ParseError, DefusedXmlException, ValueError) as exc:
        raise ValueError(f"invalid CVAT XML in {name}: {exc}") from exc
    names = [row["file_name"] for row in payload["images"]]
    if len(names) != len(set(names)):
        raise ValueError(f"{name}: duplicate image names")
    missing = manifest.keys() - set(names)
    unexpected = set(names) - manifest.keys()
    if missing or unexpected:
        raise ValueError(f"{name}: missing={sorted(missing)}, unexpected={sorted(unexpected)}")
    if pose and (payload["boxes"] or not payload["poses"]):
        raise ValueError(f"{name}: contains boxes or no skeleton")
    if not pose and payload["poses"]:
        raise ValueError(f"{name}: put skeletons in pose.xml")
    return payload


def validate_submission(
    root: Path, seat_map: dict, thresholds: dict, *, expected_manifest: Path | None = None,
) -> list[dict]:
    """Return final OMS boxes after structural checks. Pose coverage and QC evidence remain manual."""
    for name in REQUIRED_FILES:
        path = root / name
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f"missing or empty submission file: {name}")

    manifest_path = root / PACK_MANIFEST
    if expected_manifest is not None:
        submitted = manifest_path.read_text(encoding="utf-8-sig").splitlines()
        expected = expected_manifest.read_text(encoding="utf-8-sig").splitlines()
        if submitted != expected:
            raise ValueError(f"{PACK_MANIFEST} does not match the selected class pack")
    manifest = load_manifest_by_name(manifest_path)
    pose_manifest = {name: row for name, row in manifest.items() if row["pose_required"] is True}
    if len(manifest) != 20 or len(pose_manifest) != 8 or any(row["split"] != "work" for row in manifest.values()):
        raise ValueError(f"{PACK_MANIFEST}: expected 20 work images, including 8 pose images")

    _check_reports(root)
    _check_qc_form(root / QC_FORM)

    final_boxes = []
    for name in EXPORTS:
        pose = name.endswith("/pose.xml")
        payload = _load_export(root, name, pose_manifest if pose else manifest, pose=pose)
        images = {row["image_uid"]: row for row in payload["images"]}
        if name == AFTER_OMS:
            final_boxes = payload["boxes"]
            issues = check_boxes(final_boxes, images, seat_map, thresholds)
        elif name == AFTER_POSE:
            person_seats = {(box["image_uid"], box["seat"]) for box in final_boxes if box["label"] == "person"}
            for skeleton in payload["poses"]:
                image_uid = skeleton["image_uid"]
                seat = skeleton["seat"]
                context = f"{name}: {images[image_uid]['file_name']} ({skeleton['annotation_uid']})"
                if skeleton["label"] != "person":
                    raise ValueError(f"{context}: pose label must be person")
                if seat_map["seats"].get(seat) != "observable":
                    raise ValueError(f"{context}: invalid pose seat {seat!r}")
                if (image_uid, seat) not in person_seats:
                    raise ValueError(f"{context}: no person box at seat {seat} in final OMS")
            issues = check_poses(payload["poses"], images)
        else:
            continue
        errors = [f"{row['rule_id']} {images[row['image_uid']]['file_name']}: {row['description']}"
                  for row in issues if row["severity"] == "ERROR"]
        if errors:
            raise ValueError(f"{name}: {len(errors)} ERROR(s); " + "; ".join(errors[:5]))
    return final_boxes
