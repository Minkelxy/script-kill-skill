# 剧本杀创作助手 - 快速开始指南

## 🎭 项目概述

这是一个功能强大的剧本杀（谋杀之谜）创作工具，可以帮助你快速生成完整的剧本杀游戏。

## 🚀 快速开始

### 方式一：交互式创作（推荐新手）

```bash
python script_kill_assistant.py
```

按照提示操作：
1. 输入剧本名称
2. 选择故事背景
3. 选择主题类型
4. 设置玩家数量
5. 描述故事主线
6. 自动生成完整剧本！

### 方式二：程序化使用（适合开发者）

```python
from script_kill_generator import ScriptKillGenerator, Theme

# 1. 创建生成器
generator = ScriptKillGenerator(
    theme=Theme.MURDER,  # 主题
    player_count=6       # 玩家数量 4-10
)

# 2. 生成完整剧本
script = generator.generate_full_script(
    title="豪宅谜案",
    setting="1930年代的上海滩",
    story_premise="一位富商在自家豪宅中神秘死亡..."
)

# 3. 查看结果
print(f"生成 {len(script['characters'])} 个角色")
print(f"生成 {len(script['clue_cards'])} 张线索卡")
```

## 📖 核心功能演示

### 1️⃣ 角色生成

```python
# 生成6个角色
characters = generator.generate_characters(
    setting="现代都市",
    story_premise="科技公司创始人意外身亡"
)

# 查看每个角色的详细信息
for char in characters:
    print(f"\n角色: {char.name}")
    print(f"类型: {char.role_type.value}")
    print(f"背景: {char.background}")
    print(f"秘密: {char.secrets}")
    print(f"目标: {char.objectives}")
```

**角色类型**：
- 🔪 **凶手** - 需要隐藏身份，误导调查
- 🔍 **侦探** - 负责找出真凶
- ❓ **嫌疑人** - 被怀疑的对象，需要证明清白
- 👁️ **证人** - 知道部分真相
- 🤝 **帮凶** - 凶手的同伙
- 🤫 **知情者** - 知道关键秘密

### 2️⃣ 线索卡设计

```python
# 生成线索卡
clue_cards = generator.generate_clue_cards(num_cards=10)

for clue in clue_cards:
    print(f"\n线索: {clue.title}")
    print(f"位置: {clue.location}")
    print(f"描述: {clue.description}")
    if clue.is_damning:
        print("⚠️ 重要：对凶手不利")
```

### 3️⃣ 情节流程设计

```python
# 设计4阶段游戏流程
plot_points = generator.design_plot_structure(game_phases=4)

for i, phase in enumerate(plot_points, 1):
    print(f"\n第{i}阶段：{phase.timing}")
    print(f"内容：{phase.event}")
    stars = "⭐" * phase.revelation_level
    print(f"揭示程度：{stars}")
```

**游戏流程**：
- 第1阶段：开场介绍 - 自我介绍和背景陈述
- 第2阶段：调查 - 搜查现场，发现线索
- 第3阶段：质询 - 互相追问，建立嫌疑
- 第4阶段：高潮 - 关键证据揭示，真相大白

### 4️⃣ 完整剧本导出

```python
# 生成并导出剧本
script = generator.generate_full_script(
    title="我的剧本杀",
    setting="欧式豪宅",
    story_premise="一个惊天秘密..."
)

# 导出为JSON
import json
with open('my_script.json', 'w', encoding='utf-8') as f:
    json.dump(script, f, ensure_ascii=False, indent=2)

print("✅ 剧本已导出到 my_script.json")
```

## 🎯 主题类型

```python
from script_kill_generator import Theme

# 可用的主题
Theme.MURDER        # 谋杀
Theme.THEFT         # 盗窃
Theme.KIDNAPPING    # 绑架
Theme.ESPIONAGE     # 谍战
Theme.SUPERNATURAL  # 灵异
Theme.SCI_FI        # 科幻
Theme.HISTORICAL    # 历史
Theme.CONTEMPORARY  # 现代
```

## 💡 使用示例

### 示例1：豪门恩怨主题

```python
generator = ScriptKillGenerator(
    theme=Theme.MURDER,
    player_count=8
)

script = generator.generate_full_script(
    title="豪门恩怨",
    setting="欧式豪宅",
    story_premise="继承遗产的关键时刻，家族掌门人突然死亡..."
)
```

### 示例2：谍战特工作风

```python
generator = ScriptKillGenerator(
    theme=Theme.ESPIONAGE,
    player_count=7
)

script = generator.generate_full_script(
    title="暗战",
    setting="冷战时期的柏林",
    story_premise="情报部门出现叛徒，关键情报即将泄露..."
)
```

### 示例3：自定义预设

```python
presets = {
    "校园悬案": {
        "theme": Theme.MURDER,
        "setting": "贵族学校",
        "player_count": 6
    },
    "医院谜云": {
        "theme": Theme.MURDER,
        "setting": "私立医院",
        "player_count": 7
    }
}

for name, config in presets.items():
    generator = ScriptKillGenerator(**config)
    script = generator.generate_full_script(
        title=f"{name}剧本",
        setting=config["setting"],
        story_premise=f"在{config['setting']}中发生的神秘事件..."
    )
    print(f"✅ 已生成{name}剧本")
```

## 🎨 扩展功能

### 生成场景描述

```python
assistant = ScriptKillAssistant()
assistant.generate_additional_content("场景描述")
```

输出示例：
```
【案发现场】
一间豪华的书房，空气中弥漫着雪茄的味道...
书桌上散落着文件，一盏台灯还亮着...
墙角有一个保险箱，门微微敞开...
```

### 生成气氛描写

```python
assistant.generate_additional_content("气氛描写")
```

输出示例：
```
【氛围设定】
背景音乐：低沉、紧张的弦乐
灯光：昏暗，偶尔有闪电效果
音效：雷雨声、时钟滴答声
```

### 生成主持指南

```python
assistant.generate_additional_content("主持提示")
```

输出示例：
```
【DM主持指南】
1. 游戏开始前，让每位玩家阅读自己的角色卡
2. 第一轮让大家自由搜查和交流
3. 第二轮开始质询环节，每人至少被质询一次
...
```

## 📊 查看生成的内容

### 查看所有角色

```python
assistant = ScriptKillAssistant()
assistant.interactive_setup()
assistant.display_all_characters()
```

### 查看角色详情

```python
assistant.display_character_details(0)  # 查看第1个角色
```

### 查看线索卡

```python
assistant.display_clue_cards()
```

### 查看游戏流程

```python
assistant.display_plot_structure()
```

## 🔧 运行测试

验证所有功能正常运行：

```bash
python test_script_kill.py
```

应该看到：
```
============================================================
🎭 剧本杀创作助手 - 功能测试
============================================================

🧪 测试1：角色生成功能
   ✅ 角色生成功能正常

🧪 测试2：线索卡生成功能
   ✅ 线索卡生成功能正常

...

📊 测试结果：5 通过，0 失败

🎉 所有测试通过！剧本杀创作助手运行正常！
```

## 📝 查看示例

学习更多使用方式：

```bash
python examples.py
```

## 🎯 最佳实践

### 1. 选择合适的主题

- **谋杀** - 最经典的剧本杀类型
- **谍战** - 适合喜欢间谍、特工题材的玩家
- **灵异** - 适合喜欢恐怖、悬疑题材的玩家

### 2. 合理设置玩家数量

- **4-5人** - 适合新手，简单易上手
- **6-7人** - 标准配置，节奏适中
- **8-10人** - 适合资深玩家，复杂度高

### 3. 设计引人入胜的背景

好的故事背景应该：
- 包含复杂的人物关系
- 有足够的动机和秘密
- 留有推理的空间

### 4. 合理分配线索

- 关键线索：直接指向凶手
- 辅助线索：提供背景信息
- 误导线索：增加推理难度

## ❓ 常见问题

**Q: 如何调整角色数量？**
A: 在创建生成器时设置 `player_count` 参数，范围4-10。

**Q: 如何导出剧本？**
A: 使用 `export_to_file()` 方法，可以导出为JSON格式。

**Q: 如何自定义线索卡？**
A: 修改 `clue_templates` 列表，添加你想要的线索卡模板。

**Q: 支持哪些语言？**
A: 当前版本仅支持中文，其他语言可以在模板中修改。

## 🎉 下一步

1. ✅ 运行交互式程序创建你的第一个剧本
2. ✅ 查看示例代码了解高级功能
3. ✅ 运行测试确保功能正常
4. ✅ 开始创作你的剧本杀游戏！

祝你创作愉快！🎭✨
