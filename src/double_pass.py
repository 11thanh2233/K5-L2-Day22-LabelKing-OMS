"""So sánh hai lượt gán độc lập (CVAT for images 1.1) trên cùng ảnh.

Box: ghép bằng IoU (dùng oms_lab.match), báo box thiếu/thừa, sai lớp, lệch thuộc tính
và IoU dưới ngưỡng theo cạnh ngắn (cùng ngưỡng với rubric).
Pose: ghép skeleton theo `seat`, báo điểm lệch trạng thái, lệch tọa độ quá dung sai
và nghi đảo trái/phải ảnh (bản lật khớp tốt hơn bản gốc).

Kết quả là CSV cùng cột với qc/review_log.csv, status=open, để reviewer đối chiếu ảnh
rồi đổi trạng thái. Công cụ không tự quyết bản nào đúng.

    python src/double_pass.py --a exports/before/oms.xml --b <lượt_2>.xml --out reports/double_oms.csv
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from oms_lab.match import iou, match_boxes  # noqa: E402
from oms_lab.schema import short_side  # noqa: E402
from oms_lab.xmlio import parse_cvat_images  # noqa: E402

BOX_ATTRS = ("seat", "age", "belt", "can_review")
SIDE_SWAP = {2: 3, 3: 2, 4: 5, 5: 4, 6: 7, 7: 6, 8: 9, 9: 8, 10: 11, 11: 10,
             12: 13, 13: 12, 14: 15, 15: 14, 16: 17, 17: 16}


def iou_bar(bbox: list[float]) -> float | None:
    side = short_side(bbox)
    if side < 20:
        return None
    return 0.70 if side < 50 else 0.85


def _boxes(image: dict) -> list[dict]:
    return [dict(box, annotation_uid=f"{image['name']}#b{i}") for i, box in enumerate(image["boxes"], 1)]


def compare_boxes(name: str, a: list[dict], b: list[dict]) -> list[tuple[str, str]]:
    issues = []
    result = match_boxes(a, b, 0.5)
    for pair in result["matches"]:
        x, y = pair["gold"], pair["pred"]
        tag = f"{x['label']}@{x['attributes'].get('seat', '?')}"
        if x["label"] != y["label"]:
            issues.append((name, f"{tag}: lớp khác nhau {x['label']} / {y['label']}"))
        for key in BOX_ATTRS:
            va, vb = x["attributes"].get(key), y["attributes"].get(key)
            if va != vb:
                issues.append((name, f"{tag}: {key} khác nhau {va} / {vb}"))
        bar = iou_bar(x["bbox"])
        if bar is not None and pair["iou"] < bar:
            issues.append((name, f"{tag}: IoU {pair['iou']:.2f} dưới ngưỡng {bar:.2f}"))
    for side, rows in (("chỉ có ở lượt A", result["unmatched_gold"]), ("chỉ có ở lượt B", result["unmatched_pred"])):
        for box in rows:
            issues.append((name, f"{box['label']}@{box['attributes'].get('seat', '?')} {side}"))
    return issues


def _pose_errors(a: dict, b: dict, tol: dict) -> tuple[int, int]:
    state = far = 0
    for pid, pa in a.items():
        pb = b.get(pid)
        if pb is None or pa["state"] != pb["state"]:
            state += 1
            continue
        if pa["state"] == "outside" or pa["x"] is None or pb["x"] is None:
            continue
        limit = tol[pa["state"]]
        if abs(pa["x"] - pb["x"]) > limit or abs(pa["y"] - pb["y"]) > limit:
            far += 1
    return state, far


def compare_poses(name: str, a: list[dict], b: list[dict], tol: dict) -> list[tuple[str, str]]:
    issues = []
    by_seat_b = {p["attributes"].get("seat"): p for p in b}
    seats_a = set()
    for pose in a:
        seat = pose["attributes"].get("seat")
        seats_a.add(seat)
        other = by_seat_b.get(seat)
        if other is None:
            issues.append((name, f"skeleton@{seat} chỉ có ở lượt A"))
            continue
        pa = {p["id"]: p for p in pose["points"]}
        pb = {p["id"]: p for p in other["points"]}
        state, far = _pose_errors(pa, pb, tol)
        flipped = {SIDE_SWAP.get(k, k): v for k, v in pb.items()}
        f_state, f_far = _pose_errors(pa, flipped, tol)
        if f_state + f_far < state + far and far >= 4:
            issues.append((name, f"skeleton@{seat}: nghi đảo ID trái/phải ảnh ({far} điểm lệch, lật còn {f_far})"))
        elif state or far:
            issues.append((name, f"skeleton@{seat}: {state} điểm khác trạng thái, {far} điểm lệch quá dung sai"))
    for seat in by_seat_b.keys() - seats_a:
        issues.append((name, f"skeleton@{seat} chỉ có ở lượt B"))
    return issues


def compare(path_a: Path, path_b: Path, tol: dict | None = None) -> list[tuple[str, str]]:
    tol = tol or {"visible": 5.0, "occluded": 20.0}
    a = {img["name"]: img for img in parse_cvat_images(path_a)["images"]}
    b = {img["name"]: img for img in parse_cvat_images(path_b)["images"]}
    issues = []
    for name in sorted(a.keys() & b.keys()):
        issues += compare_boxes(name, _boxes(a[name]), _boxes(b[name]))
        issues += compare_poses(name, a[name]["poses"], b[name]["poses"], tol)
    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--a", required=True, type=Path, help="lượt gán thứ nhất")
    parser.add_argument("--b", required=True, type=Path, help="lượt gán độc lập thứ hai")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--reviewer", default="")
    args = parser.parse_args(argv)
    issues = compare(args.a, args.b)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("image", "issue", "status", "reason", "reviewer"))
        for name, text in issues:
            writer.writerow((name, text, "open", "", args.reviewer))
    print(f"{len(issues)} differences -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
