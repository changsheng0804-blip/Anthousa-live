#!/usr/bin/env python3
"""安托萨（Anthousa）一键离线验收脚本。

无需任何外部 API Key，本地一条命令串联验证 3 条核心活标本与治理护栏：
  1. 闭环 1 · 规则底账重放（engine/build_all.py）
  2. 闭环 1 · 建筑语法与裁决单元测试（engine/test_grammar_rules.py）
  3. 闭环 2 · 狄奥多西广场第 65 年 305 人户籍逐人对账（tools/cs/scene/check_forum_cast.py）
  4. 闭环 3 · 南港等轴重绘瓦片完整性与接缝账本校验（iso/meta.json + 瓦片文件 + nangang_seams.json）
  5. 治理护栏 · 文档路径不漂移（tools/check_docs.py）与静态开关未过期（tools/check_flags.py）

用法：
  python3 tools/verify_all.py            # 完整验收
  python3 tools/verify_all.py --quick    # 跳过 build_all.py 重建，仅跑快检
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_step(title: str, cmd: list[str]) -> bool:
    t0 = time.time()
    print(f"\n── {title} ──")
    proc = subprocess.run(cmd, cwd=ROOT)
    dt = time.time() - t0
    ok = proc.returncode == 0
    print(f"{'✓ PASS' if ok else '✗ FAIL'} ({dt:.1f}s): {title}")
    return ok


def check_iso_integrity() -> bool:
    t0 = time.time()
    title = "闭环 3 · 南港等轴瓦片与接缝账本完整性校验"
    print(f"\n── {title} ──")
    iso_dir = ROOT / "docs" / "living" / "nodes" / "nangang" / "iso"
    meta_path = iso_dir / "meta.json"
    if not meta_path.exists():
        print(f"✗ 缺少 {meta_path}")
        return False
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    missing = []
    total = 0
    for lvl in meta["levels"]:
        z, nx, ny = lvl["z"], lvl["nx"], lvl["ny"]
        for x in range(nx):
            for y in range(ny):
                total += 1
                p = iso_dir / f"z{z}" / f"{x}_{y}.jpg"
                if not p.exists() or p.stat().st_size == 0:
                    missing.append(str(p.relative_to(ROOT)))
    seams_path = ROOT / "docs" / "cs" / "lookdev" / "iso_repaint" / "nangang_seams.json"
    seams_ok = seams_path.exists()
    seams_summary = ""
    if seams_ok:
        seams = json.loads(seams_path.read_text(encoding="utf-8"))
        seams_summary = (
            f" | 接缝闸门记录: failing_seams={seams.get('failing_seams')}, "
            f"edge_ratio_median={seams.get('seams', {}).get('edge_ratio_median')}"
        )
    ok = (len(missing) == 0) and seams_ok
    if missing:
        print(f"✗ 缺失 {len(missing)}/{total} 张瓦片: {missing[:5]}")
    else:
        print(f"✓ 全部 {total} 张三级等轴瓦片完好 ({meta['W']}x{meta['H']}){seams_summary}")
    print(f"{'✓ PASS' if ok else '✗ FAIL'} ({time.time() - t0:.1f}s): {title}")
    return ok


def main() -> int:
    quick = "--quick" in sys.argv
    py = sys.executable
    steps: list[tuple[str, list[str]]] = []
    if not quick:
        steps.append(("闭环 1 · 底账从源头重建与历史验收 (engine/build_all.py)", [py, "engine/build_all.py"]))
    steps.extend([
        ("闭环 1 · 建筑语法规则单元测试 (engine/test_grammar_rules.py)", [py, "engine/test_grammar_rules.py"]),
        ("闭环 2 · 狄奥多西广场 302 人户籍逐人对账 (check_forum_cast.py)", [py, "tools/cs/scene/check_forum_cast.py"]),
        ("治理护栏 · 静态功能开关未过期 (tools/check_flags.py)", [py, "tools/check_flags.py"]),
        ("治理护栏 · AGENTS.md / NOW.md 路径对齐 (tools/check_docs.py)", [py, "tools/check_docs.py"]),
    ])

    results = [run_step(title, cmd) for title, cmd in steps]
    results.append(check_iso_integrity())

    passed = sum(results)
    total = len(results)
    print(f"\n========================================")
    print(f"安托萨离线验收汇总: {passed}/{total} 通过")
    print(f"========================================")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
