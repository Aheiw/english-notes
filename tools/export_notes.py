"""Export the English folder from Obsidian vault into Quartz content/."""
from pathlib import Path
import argparse
import shutil

PROJECT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', required=True, help='Source English notes folder')
    args = parser.parse_args()

    source = Path(args.source)
    content = PROJECT / 'content'
    if content.exists():
        shutil.rmtree(content)
    content.mkdir(parents=True, exist_ok=True)

    count = 0
    for p in sorted(source.rglob('*.md')):
        rel = p.relative_to(source)
        dst = content / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dst)
        count += 1

    index_md = content / 'index.md'
    index_md.write_text(
        """---
title: 英语知识库
---

# 英语解题路线与知识库

> [!info] 题型实战速查
> - [[语法填空|语法填空解题路线与速查]]（有提示词 / 无提示词双流程与高频避坑）
> - [[完形填空|完形填空解题路线与速查]]（六大词性路线与词汇使用前提自查表）
> - [[七选五|七选五解题路线与速查]]（7 类选项信号标注、位置意识与先错后对）
> - [[阅读理解|阅读理解实战解题路线与速查]]（主旨/细节分支、转折信号与干扰项避坑）
> - [[积累|英语语法进阶积累笔记]]（日常高频考点与搭配补充）
""",
        encoding='utf-8',
    )
    print({'markdown': count, 'index': True})


if __name__ == '__main__':
    main()
