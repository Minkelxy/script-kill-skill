"""
剧本杀创作助手使用示例

展示如何使用剧本杀创作助手生成和管理剧本杀游戏
"""

from script_kill_generator import (
    ScriptKillGenerator,
    Theme
)


def example_basic_usage():
    """基础使用示例"""
    print("=" * 60)
    print("示例1：创建基础剧本杀")
    print("=" * 60)
    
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
    
    print(f"\n剧本标题：{script['title']}")
    print(f"时代背景：{script['setting']}")
    print(f"故事主线：{script['premise']}")
    print(f"\n生成角色数量：{len(script['characters'])}")
    print(f"生成线索卡数量：{len(script['clue_cards'])}")
    print(f"游戏流程阶段：{len(script['plot_structure'])}")


def example_custom_theme():
    """自定义主题示例"""
    print("\n" + "=" * 60)
    print("示例2：使用谍战主题")
    print("=" * 60)
    
    generator = ScriptKillGenerator(
        theme=Theme.ESPIONAGE,
        player_count=8
    )
    
    # 只生成角色
    characters = generator.generate_characters(
        setting="1940年代的重庆",
        story_premise="军统内部出现了叛徒..."
    )
    
    print(f"\n生成 {len(characters)} 个角色：")
    for char in characters:
        print(f"  - {char.name}：{char.role_type.value}")


def example_detailed_view():
    """详细查看示例"""
    print("\n" + "=" * 60)
    print("示例3：查看角色详细信息")
    print("=" * 60)
    
    generator = ScriptKillGenerator(player_count=4)
    characters = generator.generate_characters(
        setting="现代都市",
        story_premise="科技公司创始人意外身亡..."
    )
    
    # 查看第一个角色的详细信息
    if characters:
        char = characters[0]
        print(f"\n角色姓名：{char.name}")
        print(f"角色类型：{char.role_type.value}")
        print(f"背景故事：{char.background}")
        print(f"\n隐藏秘密：")
        for secret in char.secrets:
            print(f"  • {secret}")
        print(f"\n不在场证明：{char.alibi}")
        print(f"\n角色目标：")
        for obj in char.objectives:
            print(f"  • {obj}")


def example_with_presets():
    """使用预设模板"""
    print("\n" + "=" * 60)
    print("示例4：使用预设模板快速生成")
    print("=" * 60)
    
    presets = {
        "豪门恩怨": {
            "theme": Theme.MURDER,
            "setting": "欧式豪宅",
            "player_count": 8
        },
        "校园悬案": {
            "theme": Theme.MURDER,
            "setting": "贵族学校",
            "player_count": 6
        },
        "特工行动": {
            "theme": Theme.ESPIONAGE,
            "setting": "冷战时期的柏林",
            "player_count": 7
        }
    }
    
    for preset_name, config in presets.items():
        print(f"\n🎬 预设：{preset_name}")
        
        generator = ScriptKillGenerator(
            theme=config["theme"],
            player_count=config["player_count"]
        )
        
        script = generator.generate_full_script(
            title=f"{preset_name}剧本",
            setting=config["setting"],
            story_premise=f"在{config['setting']}中发生的神秘事件..."
        )
        
        print(f"  角色数：{len(script['characters'])}")
        print(f"  线索卡：{len(script['clue_cards'])}")


if __name__ == "__main__":
    example_basic_usage()
    print("\n")
    example_custom_theme()
    print("\n")
    example_detailed_view()
    print("\n")
    example_with_presets()
    
    print("\n" + "=" * 60)
    print("✅ 所有示例运行完成！")
    print("=" * 60)
