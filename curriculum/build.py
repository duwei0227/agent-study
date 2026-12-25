"""从知识主题和依赖生成课程目录及反查表。只使用 Python 标准库。"""
from collections import defaultdict
from graphlib import TopologicalSorter
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
PLAN = HERE.parent / "Agent-Study-课程规划.md"
STAGES = ["模型交互基础与 SDK", "通用 Agent 内核", "Agent Framework 与通用 Agent Tool"]


def label(old):
    return "综合" if old == "3.end" else "M" + old


def stage(part):
    return 1 + (part > 6) + (part > 18)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def build(text):
    parts, chapters, nodes, owners, graph = {}, {}, {}, {}, {}
    modules = dict(re.findall(r"^## (\d+\.\d+) (.+)$", PLAN.read_text(), re.M))
    modules["3.end"] = "阶段三综合验收"
    part = 0
    for line in text.splitlines():
        if not line or line.startswith("#"):
            continue
        if line.startswith("@"):
            num, title, output = line[1:].split("|")
            part = int(num)
            require(part == len(parts) + 1, line)
            parts[part] = title, output
            continue
        key, old, deps, title, topics, test = line.split("|")
        require(key not in chapters and re.fullmatch("[a-z][a-z0-9]*", key), key)
        require(old in modules and int(old[0]) == stage(part), line)
        prereqs = [] if deps == "-" else deps.split()
        require(bool(prereqs) == bool(chapters), "仅首章可无前置 " + key)
        chapters[key] = part, old, title, test, prereqs
        for j, topic in enumerate(topics.split("/"), 1):
            require(topic and topic not in owners, "主题重复或为空 " + topic)
            node = f"{key}.{j}"
            nodes[node] = topic
            owners[topic] = node
            graph[node] = prereqs if j == 1 else [f"{key}.{j-1}"]
    require(len(parts) == 35 and {c[0] for c in chapters.values()} == set(parts), "篇目缺失")
    require({c[1] for c in chapters.values()} == set(modules), "原模块覆盖不完整")
    used = {d for ds in graph.values() for d in ds}
    require(used <= nodes.keys(), f"找不到前置 {used - nodes.keys()}")
    list(TopologicalSorter(graph).static_order())
    require(set(nodes) - used == {next(reversed(nodes))}, "有知识点未接入最终验收")
    # 章节保持完整。多个章节可同时学习时，按篇和原表次序选择。
    dependencies = {k: {d.split(".")[0] for d in v[4]} for k, v in chapters.items()}
    order = {}
    while len(order) < len(chapters):
        ready = [k for k in chapters if k not in order and dependencies[k] <= order.keys()]
        require(ready, "章间循环，需要重新合并主题")
        key = min(ready, key=lambda k: chapters[k][0])
        require(not order or chapters[key][0] >= chapters[next(reversed(order))][0], "跨篇前置倒置")
        order[key] = len(order) + 1

    def number(node):
        k, j = node.split(".")
        return f"{order[k]}.{j}"

    def link(key, label, prefix=""):
        return f"[{label}]({prefix}#ch-{key})"

    by_part, by_old, uses = defaultdict(list), defaultdict(list), defaultdict(list)
    for k in order:
        part, old, _, _, deps = chapters[k]
        by_part[part].append(k)
        by_old[old].append(k)
        for d in deps:
            uses[d].append(k)
    count = f"{len(parts)} 篇、{len(order)} 章、{len(nodes)} 节"
    toc = ["# 从零构建通用 AI Agent｜V3.2 篇章目录",
           "[课程总纲](../Agent-Study-课程规划.md) · [知识归属与前置关系](ownership.md)",
           f"全书共 {count}。章号全书连续，节号采用“章.节”。M 前缀表示原验收模块，例如 M1.3 与书中第 1 章第 3 节含义不同。每章标题是学习目标，章末给出通过条件。",
           "| 阶段 | 篇 | 章 | 节 |\n|---|---:|---:|---:|"]
    for idx, title in enumerate(STAGES, 1):
        groups = [p for p in parts if stage(p) == idx]
        keys = [k for p in groups for k in by_part[p]]
        total = sum(n.split(".")[0] in keys for n in nodes)
        toc[-1] += f"\n| {title} | {len(groups)} | {len(keys)} | {total} |"
    toc.append("## 按篇跳转\n\n" + "\n".join(
        f"- [第{p}篇　{title}](#part-{p})　{out}" for p, (title, out) in parts.items()))
    matrix = ["# V3.2｜知识点归属与前置依赖",
              "[书籍目录](README.md) · [归属原则及调整记录](decisions.md) · [源数据](topics.txt)",
              "每一节是一个知识点的主讲位置。章内按节递进，首节列出来自其他章的直接前置。右栏仅列跨章直接复用，后续章节只讲新增问题。前置表示当前设计所需的教学基础，排在前面的其他篇可作为推荐顺序。",
              "## 从原验收模块查找新章",
              "| 原模块 | 新章（按授课顺序） |\n|---|---|"]
    for old, title in modules.items():
        refs = "、".join(link(k, str(order[k]), "README.md") for k in by_old[old])
        matrix[-1] += f"\n| {label(old)} {title} | {refs} |"
    for p, (title, out) in parts.items():
        if p in (1, 7, 19):
            toc.append(f"## 阶段{stage(p)}　{STAGES[stage(p)-1]}")
        toc.extend([f'<a id="part-{p}"></a>', f"### 第{p}篇　{title}", "篇末交付　" + out])
        matrix.extend([f"## 第{p}篇　{title}", "| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |\n|---|---|---|---|"])
        for k in by_part[p]:
            _, old, name, test, deps = chapters[k]
            prior = "、".join(link(d.split(".")[0], number(d)) for d in deps) or "起点"
            toc.extend([f'<a id="ch-{k}"></a>', f"#### 第{order[k]}章　{name}",
                        f"前置　{prior}　·　验收模块 {label(old)}"])
            items = []
            for node, topic in nodes.items():
                if not node.startswith(k + "."):
                    continue
                items.append(f"- {number(node)}　{topic}")
                future = "、".join(link(x, str(order[x]), "README.md") for x in uses[node])
                before = "、".join(map(number, graph[node])) or "起点"
                matrix[-1] += f'\n| {link(k, number(node), "README.md")} | {topic} | {before} | {future or "—"} |'
            toc.extend(["\n".join(items), f"**验收**　{test}。"])
    print(count)
    return {"README.md": toc, "ownership.md": matrix}


if __name__ == "__main__":
    for filename, paragraphs in build((HERE / "topics.txt").read_text()).items():
        dest = HERE / filename
        output = "\n\n".join(paragraphs) + "\n"
        if "--check" in sys.argv:
            require(dest.read_text() == output, f"需重新生成 {filename}")
        else:
            dest.write_text(output)
