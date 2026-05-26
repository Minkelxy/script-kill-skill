# script-kill-skill

## 剧本杀创作助手

这是一个强大的剧本杀（谋杀之谜）游戏创作工具，帮助创作者快速生成完整的剧本杀游戏，包括角色设计、情节构建、线索卡设计等核心功能。

## 功能特性

### 🎭 角色系统
- **角色类型**：凶手、侦探、嫌疑人、证人、帮凶、知情者
- **自动分配**：根据玩家数量智能分配角色类型
- **背景故事**：自动生成丰富的角色背景
- **隐藏秘密**：每个角色都有独特的秘密
- **人际关系**：自动建立角色间的社交网络
- **不在场证明**：为每个角色设计合理的不在场证明
- **角色目标**：明确的游戏目标增加互动性

### 🔍 线索卡系统
- **多样线索**：生成各种类型的线索卡（证据、文件、物品等）
- **可信度设计**：线索分为可信、存疑、伪造等级别
- **不利标记**：标记对凶手不利的关键证据
- **位置分配**：合理的线索分布设计

### 📖 情节设计
- **多阶段流程**：开场介绍 → 调查 → 质询 → 高潮
- **揭示层次**：渐进式的真相揭示机制
- **流程控制**：清晰的游戏阶段划分

### 🎯 主题支持
- 谋杀、盗窃、绑架、谍战、灵异、科幻、历史、现代等多种主题

## 快速开始

### 交互式使用

```bash
python script_kill_assistant.py
```

按照提示输入剧本信息，即可生成完整的剧本杀游戏。

### 程序化使用

```python
from script_kill_generator import ScriptKillGenerator, Theme

# 创建生成器
generator = ScriptKillGenerator(
    theme=Theme.MURDER,
    player_count=6
)

# 生成完整剧本
script = generator.generate_full_script(
    title="豪宅谜案",
    setting="1930年代的上海滩",
    story_premise="一位富商在自家豪宅中神秘死亡..."
)

# 查看结果
print(f"角色数量: {len(script['characters'])}")
print(f"线索卡数量: {len(script['clue_cards'])}")
```

## 示例代码

查看 `examples.py` 了解详细使用方式：

```bash
python examples.py
```

运行所有示例：

- 基础剧本杀创建
- 自定义主题使用
- 角色详细信息查看
- 预设模板快速生成

## 测试

运行测试套件验证功能：

```bash
python test_script_kill.py
```

## 项目结构

```
script-kill-skill/
├── skill.json                    # Skill配置文件
├── script_kill_generator.py      # 核心生成器
├── script_kill_assistant.py      # 交互式界面
├── examples.py                   # 使用示例
├── test_script_kill.py          # 测试脚本
└── README.md                     # 项目文档
```

## 使用示例

### 示例1：创建豪门恩怨主题

```python
generator = ScriptKillGenerator(
    theme=Theme.MURDER,
    player_count=8
)

script = generator.generate_full_script(
    title="豪门恩怨",
    setting="欧式豪宅",
    story_premise="一个惊天秘密即将浮出水面..."
)
```

### 示例2：查看角色详情

```python
characters = generator.generate_characters()

for char in characters:
    print(f"\n角色: {char.name}")
    print(f"类型: {char.role_type.value}")
    print(f"背景: {char.background}")
    print(f"秘密: {char.secrets}")
```

### 示例3：自定义游戏流程

```python
# 设计4阶段游戏流程
plot_points = generator.design_plot_structure(game_phases=4)

for phase in plot_points:
    print(f"阶段: {phase.timing}")
    print(f"内容: {phase.event}")
    print(f"揭示程度: {phase.revelation_level}")
```

## 角色类型说明

| 角色类型 | 说明 | 典型目标 |
|---------|------|---------|
| 凶手 | 真正的凶手 | 隐藏身份，误导调查 |
| 侦探 | 调查者 | 找出真凶，还原真相 |
| 嫌疑人 | 被怀疑的对象 | 证明清白，找出真凶 |
| 证人 | 目击者 | 回忆细节，决定是否透露 |
| 帮凶 | 凶手的帮凶 | 帮助凶手脱罪 |
| 知情者 | 知道部分真相 | 观察局势，选择时机 |

## 游戏流程

### 第一阶段：开场介绍
- 玩家阅读角色卡
- 自我介绍和背景陈述
- 初步了解彼此关系

### 第二阶段：第一轮调查
- 搜查现场
- 发现初步线索
- 自由交流和讨论

### 第三阶段：质询环节
- 玩家互相质询
- 深入追问细节
- 建立嫌疑关系

### 第四阶段：高潮揭露
- 关键证据出现
- 真相逐渐浮出水面
- 指认凶手，揭示结局

## 扩展功能

### 生成额外内容

```python
assistant = ScriptKillAssistant()

# 生成场景描述
assistant.generate_additional_content("场景描述")

# 生成气氛描写
assistant.generate_additional_content("气氛描写")

# 生成主持提示
assistant.generate_additional_content("主持提示")
```

### 导出剧本

```python
assistant = ScriptKillAssistant()
assistant.interactive_setup()
assistant.export_to_file("我的剧本杀.json")
```

## 技术栈

- Python 3.8+
- 纯Python实现，无需外部依赖
- 数据类（dataclass）用于结构化数据
- 类型提示（typing）增强代码可读性
- JSON序列化支持数据导出

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 作者

Script Kill Studio

## 版本

v1.0.0
