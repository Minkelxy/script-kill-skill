"""
剧本杀创作助手测试脚本

用于测试剧本杀创作助手的各项功能
"""

from script_kill_generator import (
    ScriptKillGenerator,
    Theme,
    RoleType
)
import json


def test_character_generation():
    """测试角色生成功能"""
    print("🧪 测试1：角色生成功能")
    
    generator = ScriptKillGenerator(player_count=6)
    characters = generator.generate_characters(
        setting="现代都市",
        story_premise="科技公司创始人神秘死亡"
    )
    
    assert len(characters) == 6, "应该生成6个角色"
    
    has_killer = any(c.role_type == RoleType.KILLER for c in characters)
    has_detective = any(c.role_type == RoleType.DETECTIVE for c in characters)
    
    assert has_killer, "应该有凶手角色"
    assert has_detective, "应该有侦探角色"
    
    print("   ✅ 角色生成功能正常")
    return True


def test_clue_card_generation():
    """测试线索卡生成功能"""
    print("\n🧪 测试2：线索卡生成功能")
    
    generator = ScriptKillGenerator(player_count=6)
    clue_cards = generator.generate_clue_cards(num_cards=10)
    
    assert len(clue_cards) == 10, "应该生成10张线索卡"
    
    has_damning = any(clue.is_damning for clue in clue_cards)
    assert has_damning, "应该有对凶手不利的线索卡"
    
    print("   ✅ 线索卡生成功能正常")
    return True


def test_plot_structure():
    """测试情节结构设计功能"""
    print("\n🧪 测试3：情节结构设计功能")
    
    generator = ScriptKillGenerator(player_count=6)
    plot_points = generator.design_plot_structure(game_phases=4)
    
    assert len(plot_points) == 4, "应该有4个情节阶段"
    
    assert plot_points[0].revelation_level == 0, "开场阶段揭示程度应为0"
    assert plot_points[-1].revelation_level == 3, "高潮阶段揭示程度应为3"
    
    print("   ✅ 情节结构设计功能正常")
    return True


def test_full_script_generation():
    """测试完整剧本生成功能"""
    print("\n🧪 测试4：完整剧本生成功能")
    
    generator = ScriptKillGenerator(
        theme=Theme.MURDER,
        player_count=6
    )
    
    script = generator.generate_full_script(
        title="测试剧本",
        setting="测试场景",
        story_premise="测试故事"
    )
    
    assert "title" in script
    assert "characters" in script
    assert "clue_cards" in script
    assert "plot_structure" in script
    
    assert len(script["characters"]) == 6
    assert len(script["clue_cards"]) >= 8
    assert len(script["plot_structure"]) == 4
    
    print("   ✅ 完整剧本生成功能正常")
    return True


def test_json_export():
    """测试JSON导出功能"""
    print("\n🧪 测试5：JSON导出功能")
    
    generator = ScriptKillGenerator(player_count=4)
    script = generator.generate_full_script(
        title="导出测试剧本",
        setting="测试背景",
        story_premise="导出测试故事"
    )
    
    json_str = json.dumps(script, ensure_ascii=False, indent=2)
    
    assert "导出测试剧本" in json_str
    assert "characters" in json_str
    
    print("   ✅ JSON导出功能正常")
    return True


def run_all_tests():
    """运行所有测试"""
    print("=" * 60)
    print("🎭 剧本杀创作助手 - 功能测试")
    print("=" * 60)
    print()
    
    tests = [
        test_character_generation,
        test_clue_card_generation,
        test_plot_structure,
        test_full_script_generation,
        test_json_export
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
        except AssertionError as e:
            print(f"   ❌ 测试失败: {e}")
            failed += 1
        except Exception as e:
            print(f"   ❌ 测试出错: {e}")
            failed += 1
    
    print()
    print("=" * 60)
    print(f"📊 测试结果：{passed} 通过，{failed} 失败")
    print("=" * 60)
    
    if failed == 0:
        print("\n🎉 所有测试通过！剧本杀创作助手运行正常！")
    else:
        print(f"\n⚠️  有 {failed} 个测试失败，请检查代码。")


if __name__ == "__main__":
    run_all_tests()
