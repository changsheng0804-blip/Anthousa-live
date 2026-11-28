# NOW · 当前现状（只覆盖不追加）

> 更新日期：2026-11-27（集中收口与大修剪里程碑）

## 当前方向
- **定位**：独立演进的开源标杆实战标本仓，专注打穿三条端到端闭环（规则底账、多代理 3D + 广场切片、等轴重绘 + 自动接缝闸门）。
- **双仓协作**：通用协作协议、治理守门员与定量视觉品控套件已抽离至独立极简框架仓（`hark-studio`），本仓库作为其「0 号真实实战案例」。
- **历史封存**：2D 栅格快照（v3–v30、cs1–cs29、liu1–liu6、旧瓦片目录）与历史多线遗迹已零丢失封存在远端分支 archive/2026-legacy 与 Tag `v2026-pre-cleanup`。

## 已有成品（全部通过离线验收）

| 活标本 | 页面入口 | 证据与自动化验收 | 状态 |
|---|---|---|---|
| **作品总览门户** | `docs/index.html` | 统一 3 分钟游览动线，串起 4 大视图与统一顶部导航 | 已上线 |
| **闭环 1 · 编年史与规则底账** | `docs/chronicle.html` | `engine/build_all.py`（8 个时代、70 年、158,697 人）+ `engine/test_grammar_rules.py` 全过 | 留 |
| **闭环 2 · 南港实时 3D 与 3 座地标** | `docs/living/nodes/nangang/3d.html` | `docs/cs/lookdev/MODULE_CONTRACT.md`、纪功柱/宁芙殿/狄奥多西广场 7 机位证据、`docs/living/nodes/nangang/3d/core.js` 可读性重构 | 留 |
| **闭环 2 · 狄奥多西广场一个下午** | `docs/living/nodes/nangang/forum.html` | `tools/cs/scene/check_forum_cast.py`（修复 `tools/cs/people/zoning.py` 跨平台稳定排序，302 人逐人对账全过）；移动端 `preview` 档自动跳过远端港区 `props` 与自适应人群 LOD | 留 |
| **闭环 3 · 南港等轴手绘全图** | `docs/living/nodes/nangang/iso.html` | `docs/cs/lookdev/iso_repaint/nangang_seams.json`（接缝闸门 v2）+ 115 张三级瓦片完整 + 5 处校准底账地标热区直达 3D | 留 |

## 工程治理现状
- **工作树瘦身**：从 ~604 MB / 7,208 文件收敛至 ~44 MB；`docs/` 从 ~595 MB 降至 ~43 MB。
- **CI 与一键验收**：`.github/workflows/ci.yml` 已改为 `main` 每次 `push` 自动执行 `tools/verify_all.py`。
- **开关与文档守门**：`docs/flags.json` 过期开关已清零；`tools/check_flags.py` 与 `tools/check_docs.py` 全绿。
- **修剪记录**：已登记进 `tools/cs/governance/verdicts.json`。

## 下一步（低频高质演进）
1. 在 Mac / iPhone 真机走一遍 `docs/index.html` → `docs/living/nodes/nangang/iso.html` → `docs/living/nodes/nangang/forum.html` 的 3 分钟动线，记录真机帧率。
2. 确认新框架仓命名与发布后，在 `README.md` 补上框架仓正式 GitHub 链接。
3. 后续按需推进底账第 71–80 年，或新增第二处 3D 活切片（如粮仓早市 / 大宁芙殿午后）。
