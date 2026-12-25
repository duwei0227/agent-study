"""核对学习进度与 V3.2 目录，保留手工填写的记录。"""
import re
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
CATALOG = HERE.parent / "curriculum"
STATES = {"未开始", "学习中", "待验收", "已通过", "待复习"}
LEVELS = {"未评估", "需指导", "可独立", "可迁移"}


def check(progress):
    book = (CATALOG / "README.md").read_text()
    sections = {}
    for block in book.split("## 阶段")[1:]:
        stage = int(block[0])
        for number, name in re.findall(r"^- (\d+\.\d+)　(.+)$", block, re.M):
            sections[number] = (stage, name)
    deps = {}
    for line in (CATALOG / "ownership.md").read_text().splitlines():
        match = re.match(r"^\| \[(\d+\.\d+)\].*? \| .*? \| (.*?) \|", line)
        if match:
            deps[match[1]] = [] if match[2] == "起点" else match[2].split("、")
    if not sections or list(deps) != list(sections):
        raise ValueError("目录与前置表不一致")
    records = {}
    for line in progress.splitlines():
        if not line.startswith("|") or line.startswith(("| 节号", "|---")):
            continue
        n, title, state, day, minutes, level, evidence, result, refs = [
            x.strip() for x in line.strip("|").split("|")
        ]
        if n in records or n not in sections or sections[n][1] != title:
            raise ValueError(f"{n} 重复或与目录不一致")
        if state not in STATES or level not in LEVELS:
            raise ValueError(f"{n} 状态或掌握情况无效")
        if day != "—" and date.fromisoformat(day).isoformat() != day:
            raise ValueError(f"{n} 日期格式无效")
        if minutes != "—" and not minutes.isdecimal():
            raise ValueError(f"{n} 时长应为非负整数")
        if state == "已通过":
            if level not in {"可独立", "可迁移"} or any(
                x in ("", "—") for x in (day, minutes, evidence, result)
            ):
                raise ValueError(f"{n} 缺少独立完成记录或验收依据")
        records[n] = state
    if list(records) != list(sections):
        raise ValueError("学习记录有缺失或顺序与目录不同")
    for stage in sorted({s for s, _ in sections.values()}):
        group = [records[n] for n in records if sections[n][0] == stage]
        print(f"阶段{stage}　已通过 {group.count('已通过')}/{len(group)}")
    for n, state in records.items():
        missing = [d for d in deps[n] if records[d] != "已通过"]
        if missing and state != "未开始":
            print(f"{n} 前置待确认　{'、'.join(missing)}")
    for status in ("待复习", "待验收", "学习中", "未开始"):
        for n, state in records.items():
            if state == status and all(records[d] == "已通过" for d in deps[n]):
                print(f"建议下一节　{n} {sections[n][1]}（{state}）")
                return
    print("各节已通过，请核对章末与阶段验收记录。")


if __name__ == "__main__":
    check((HERE / "学习进度.md").read_text())
