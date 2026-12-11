# 救小猫！竹蜻蜓大冒险 — Papercraft 立体纸艺互动科普 RPG

> **在线直接游玩（GitHub Pages）：** [https://hellxeggplant.github.io/bamboo-copter-papercraft-rpg/](https://hellxeggplant.github.io/bamboo-copter-papercraft-rpg/)

一个面向 **7–15 岁青少年的 3D 立体纸艺互动科普 RPG 网页应用**，基于 Three.js 与 `papercraft` 立体书渲染引擎打造。通过“帮小梅姐姐救下树梢上的小橘猫”的趣味任务，让孩子在欢笑试错与亲手操作中，理解**竹蜻蜓升力、迎角与失速、载重平衡、能量互逆（小风车发电）以及现代生活家电中的旋转扇叶原理**。

---

## 📸 全屏实机画面截图（1440×900）

### 0. 立体书封面与前置资源加载页（支持封面预选年龄段与中/英文）
![Papercraft Storybook Cover](docs/screenshots/cover-loader.png)

### 1. 立体纸艺村落 RPG（折纸弹起 + 移轴微距镜头 + 采集任务）
![Papercraft 3D Village](docs/screenshots/stage1-village.png)

### 2. 跟着做 · 竹蜻蜓动手工坊（4 步引导 + 亲手搓杆 + 救猫居中特写）
![Bamboo-Copter Hands-On Workshop](docs/screenshots/stage2-workshop.png)

### 3. 生活旋转力侦探 · 硫酸纸 3D 蓝图透视仪
![Everyday Spin Detective Blueprints](docs/screenshots/stage4-blueprints.png)

---

## ✨ 核心亮点

1. **正宗 Papercraft 立体纸艺视觉与纸声体验**
   * 哑光艺术卡纸材质、PCSS 柔和彩色阴影、27° 微距移轴景深（Tilt-Shift）、整座村落从彩印水彩纸面弹立的铰链弹簧动画，以及实时合成的轻柔纸张翻动与草地脚步声。
   * 界面遵循纸艺设计规范：暖奶油纤维卡纸卡片、深棕墨线框与物理按压感按钮。
2. **4 步跟着做 + 亲手搓杆发射（两阶段救猫物理谜题）**
   * 孩子可以按步骤 **① 裁纸翅 → ② 折斜角 → ③ 选方向 → ④ 在木杆区按住左右来回搓动蓄力起飞**。
   * **真实力平衡两阶段救援**：
     * 迷你小翅 / 慢速搓动 → 承载力不足，连小鱼干都带不动；
     * 标准中翅 + 25° + 顺时针 + 用力搓 → **先升空钓住小橘猫，随后因总重略大于升力，像降落伞一样带着小猫缓慢安全飘落！**
     * 宽大巨翅 + 高转速 → 升力过剩，钓住小猫后直接把猫一起吊飞上天（隐藏爆笑彩蛋）！
     * 此外还有 `0° 蚂蚁电风扇`、`逆时针全自动打洞机`、`65° 迎角失速` 等多重搞笑反馈。
3. **分龄双轨科普（启蒙版 7–10 岁 / 进阶版 11–15 岁）**
   * **启蒙版（7–10 岁）**：隐藏 `RPM / m/s / N` 等抽象单位，用孩子秒懂的直觉表达与生活类比讲解原理。
   * **进阶版（11–15 岁）**：展示专业物理量与单位，并在每个单位旁配有可点击的 **`?` 纸艺解释弹窗**，准确融入牛顿第三定律、动量守恒、伯努利效应、迎角失速（Stall）及晋代《抱朴子》历史考据。
4. **全站中 / 英文一键切换（`EN / 中文`）+ Edge-TTS 神经语音配音**
   * 覆盖 4 个舞台的全部界面、任务、NPC 吐槽、单位弹窗、双轨科普与思考题。
   * 已使用 **Edge-TTS**（中文 `zh-CN-XiaoxiaoNeural` / 英文 `en-US-AriaNeural`）将全部 50 条双语双轨台词预先合成为 `.mp3` 音频打包进 `assets/audio/`，打开网页即可享受自然流畅的有声绘本配音；修改台词后可随时运行 `python3 scripts/generate_tts.py` 一键重新生成。

---

## 🧩 架构设计：创意数据与 3D 引擎解耦

项目采用 **“创意剧本与底层原子能力分离”** 的轻量静态结构，无需后端即可直接托管运行：

```text
bamboo-copter-papercraft-rpg/
├── index.html                  # 主应用（顶部 CREATIVE_SCRIPT / CREATIVE_SCRIPT_EN 独立集中管理全部双语故事与科普内容）
├── assets/audio/               # Edge-TTS 预合成的 50 条中/英双轨神经语音 .mp3 音频
├── scripts/generate_tts.py     # 一键从 index.html 提取台词并批量重新合成 Edge-TTS 音频的脚本
├── papercraft/
│   ├── lib/                    # Papercraft 3D/2D 纸艺材质、阴影、移轴镜头与纸声引擎
│   └── harness.js              # Papercraft 3D 通用框架
└── docs/
    └── screenshots/            # 项目实机截图
```

---

## 🚀 本地运行（可选）

直接访问上方 GitHub Pages 链接即可免安装体验。如需本地二次开发：

```bash
git clone https://github.com/HellxEggplant/bamboo-copter-papercraft-rpg.git
cd bamboo-copter-papercraft-rpg
python3 -m http.server 8000
# 浏览器打开 http://localhost:8000
```

---

## 🙏 致谢

* 立体纸艺渲染管线与纸声引擎基于开源项目 [xikhar/papercraft](https://github.com/xikhar/papercraft)（MIT License）。
* 3D 渲染基于 [Three.js](https://threejs.org/)。
