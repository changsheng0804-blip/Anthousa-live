# Anthousa · 安托萨

> **一座由规则引擎裁决历史、由多智能体协作建造、由定量视觉品控把关的博斯普鲁斯古城。**

[![在线体验](https://img.shields.io/badge/在线体验-GitHub%20Pages-b85d34)](https://changsheng0804-blip.github.io/Anthousa-live/)
[![License: MIT](https://img.shields.io/badge/License-MIT-dfba74.svg)](LICENSE)

---

## 三分钟在线体验（4 个直达入口）

| 入口 | 看什么 | 背后对应的工程闭环 |
|---|---|---|
| **[作品总览门户](https://changsheng0804-blip.github.io/Anthousa-live/)** | 统一导览页与城市底账摘要 | 三条闭环总索引 |
| **[狄奥多西广场 · 第 65 年的一个下午](https://changsheng0804-blip.github.io/Anthousa-live/living/nodes/nangang/forum.html)** | 302 位真户籍市民在广场摆摊、代写状子与赶集；指人说名字、推开 4 间柱廊铺面与纪功柱小门 | 闭环 2：多代理 3D + 户籍逐人对账 |
| **[南港 · 等轴手绘全图](https://changsheng0804-blip.github.io/Anthousa-live/living/nodes/nangang/iso.html)** | 三级缩放等轴手绘全图 + 可开关的底账地标热区（点击直达 3D 现场） | 闭环 3：3D 正交分块重绘 + 自动接缝闸门 v2 |
| **[南港 · 实时 3D 与史诗地标](https://changsheng0804-blip.github.io/Anthousa-live/living/nodes/nangang/3d.html?shot=7)** | 原生 Three.js 9 模块解耦渲染器、7 个 lookdev 机位、0–70 年分期施工滑块 | 闭环 2：模块契约 + 轮廓/穿模/像素回归 |
| **[编年史与规则演化时间轴](https://changsheng0804-blip.github.io/Anthousa-live/chronicle.html)** | 建城第 1–70 年地图、中英编年史、水网/粮食/势力/灾难图层 | 闭环 1：AI 提议，代码裁决 |

### 实机画幅预览

| 狄奥多西广场第 65 年的下午（`forum.html`） | 南港等轴手绘全图（`iso.html`） | 狄奥多西凯旋门 Lookdev（`3d.html?shot=7`） |
|---|---|---|
| ![广场下午](docs/cs/lookdev/scene_forum/overview.jpg) | ![南港等轴](docs/cs/lookdev/iso_repaint/nangang_mosaic.jpg) | ![凯旋门](docs/cs/lookdev/landmarks/forum/overview_r2.jpg) |

---

## 本仓库作为“0 号实战标本”的三条端到端闭环

本项目已将通用的**多智能体协作协议、治理守门员与定量视觉品控套件**沉淀拆分为独立的极简框架仓（**[hark-studio](https://github.com/changsheng0804-blip/hark-studio)**），本仓库专注于作为最真实的复杂实战案例，保留并打穿三条可复现闭环：

```text
真实地形 (OSM + SRTM) + 规则引擎 (engine/) + 8 个十年提案 (proposals/)
        │
        ▼  [闭环 1] AI 提议，代码裁决（build_all.py + test_grammar_rules.py）
   唯一事实底账 (world.json) ──► 编年史与时间轴 (docs/chronicle.html)
        │
        ▼  [闭环 2] 矢量节点化 + 9 模块 Three.js 契约 (docs/living/nodes/nangang/3d/)
   南港实时 3D & 广场下午 (3d.html / forum.html)
        │    ├── 定量 Lookdev：轮廓 IoU / Lab L* / 穿模检测 / 逐像素回归 (tools/cs/lookdev/)
        │    └── 户籍逐人对账：302 人与第 65 年户籍一字不差 (tools/cs/scene/check_forum_cast.py)
        ▼  [闭环 3] 全局正交分块渲染 → 半窗滑动重绘 → 纠正窗修缝 + 自动接缝闸门 v2
   南港等轴手绘全图 (docs/living/nodes/nangang/iso.html)
```

---

## 快速上手与一键离线验收（无需任何 API Key）

> 本仓库已做过工作树瘦身（`main` 工作树约 44 MB）；历史全量 2D 快照（`v3`–`v30`、`cs1`–`cs29`、`liu1`–`liu6` 等）完整封存在 `archive/2026-legacy` 分支与 `v2026-pre-cleanup` Tag 中。拉取代码建议使用 `--depth 1`：

```bash
git clone --depth 1 https://github.com/changsheng0804-blip/Anthousa-live.git
cd Anthousa-live
pip install shapely numpy pillow

# 一条命令跑完：底账重放 + 语法单测 + 302 人户籍对账 + 等轴瓦片完整性 + 文档/开关治理检查
python3 tools/verify_all.py
```

本地预览在线门户（需先跑完上面的 `verify_all.py` 生成 `docs/data.json` 与 `docs/years/`）：

```bash
python3 -m http.server 8000 --directory docs
# 浏览器打开 http://127.0.0.1:8000/
```

---

## 目录结构

| 目录 | 说明 |
|---|---|
| `engine/` | 真实地形、建筑语法与规则裁决引擎、时间轴渲染（`build_all.py`） |
| `proposals/`, `rules/`, `chronicle/`, `data/`, `i18n/` | 建城第 1–70 年提案、校准参数、编年史、OSM/SRTM 原始地形 |
| `docs/index.html`, `docs/chronicle.html` | 统一展示门户与编年史时间轴查看器 |
| `docs/living/nodes/nangang/` | 南港 3D 9 模块渲染器、`forum.html`（广场下午）、`iso.html`（等轴全图） |
| `docs/cs/lookdev/` | `MODULE_CONTRACT.md`、3D Lookdev 与等轴接缝闸门的真实证据与报告 |
| `tools/verify_all.py` | 一键离线总验收脚本（CI 每次 `push` 自动执行） |
| `tools/cs/` | 节点生成、户籍人群、定量 Lookdev、广场演员与治理账本（`LAWS.md`、`verdicts.json`） |
| `AGENTS.md`, `NOW.md` | 多智能体工作室协作协议与覆盖式现状交接页 |

---

## 许可

代码采用 [MIT License](LICENSE) 开源。Three.js（`docs/living/nodes/lib/three/`）随附其原始 MIT 许可。
