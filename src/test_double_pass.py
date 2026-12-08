"""Chạy: python -m pytest src -q"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from double_pass import SIDE_SWAP, compare  # noqa: E402
from oms_lab.xmlio import write_images_xml  # noqa: E402


def person(bbox, **attrs):
    base = {"seat": "S3", "age": "adult", "belt": "unknown", "can_review": "false"}
    return {"label": "person", "bbox": bbox, "attributes": {**base, **attrs}}


def skeleton(points, seat="S3"):
    return {"label": "person", "attributes": {"seat": seat}, "points": [
        {"id": i, "x": x, "y": y, "state": "visible"} for i, (x, y) in points.items()]}


def write(tmp_path, name, boxes=(), poses=()):
    path = tmp_path / name
    write_images_xml([{"name": "a.jpg", "width": 960, "height": 640, "boxes": list(boxes), "poses": list(poses)}], path)
    return path


def test_identical_passes_have_no_issue(tmp_path):
    box = person([0, 100, 400, 639])
    assert compare(write(tmp_path, "a.xml", [box]), write(tmp_path, "b.xml", [box])) == []


def test_missing_child_and_attribute_disagreement(tmp_path):
    a = write(tmp_path, "a.xml", [person([600, 230, 814, 569], seat="S5")])
    b = write(tmp_path, "b.xml", [
        person([603, 228, 812, 568], seat="S5", age="child", can_review="true"),
        {"label": "child_seat", "bbox": [550, 207, 818, 639], "attributes": {"seat": "S5"}},
    ])
    text = " | ".join(issue for _, issue in compare(a, b))
    assert "age khác nhau adult / child" in text
    assert "can_review khác nhau false / true" in text
    assert "child_seat@S5 chỉ có ở lượt B" in text


def test_loose_box_flagged_below_rubric_iou(tmp_path):
    a = write(tmp_path, "a.xml", [person([538, 264, 959, 542], seat="S5")])
    b = write(tmp_path, "b.xml", [person([518, 262, 959, 639], seat="S5")])
    assert any("dưới ngưỡng 0.85" in issue for _, issue in compare(a, b))


def test_side_swap_detected(tmp_path):
    right = {i: (300 + 40 * (i % 2 == 0), 100 + 20 * i) for i in range(1, 18)}
    swapped = {SIDE_SWAP.get(i, i): xy for i, xy in right.items()}
    a = write(tmp_path, "a.xml", poses=[skeleton(right)])
    b = write(tmp_path, "b.xml", poses=[skeleton(swapped)])
    assert any("nghi đảo ID" in issue for _, issue in compare(a, b))
