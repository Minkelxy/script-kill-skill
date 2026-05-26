"""
剧本杀创作助手主程序

提供命令行界面和交互式创作流程
"""

from script_kill_generator import (
    ScriptKillGenerator,
    Theme,
    RoleType,
    create_script_kill_assistant
)
import json


class ScriptKillAssistant:
    """剧本杀助手交互类"""
    
    def __init__(self):
        self.generator = create_script_kill_assistant()
        self.current_project = None
    
    def interactive_setup(self):
        """交互式设置"""
        print("=" * 60)
        print("🎭 欢迎使用剧本杀创作助手")
        print("=" * 60)
        print()
        
        print("请回答以下问题来定制您的剧本杀游戏：")
        print()
        
        # 收集基本信息
        title = input("📝 请输入剧本名称：").strip()
        if not title:
            title = "神秘的谋杀案"
        
        setting = input("📍 请输入故事背景（直接回车使用默认'现代都市'）：").strip()
        if not setting:
            setting = "现代都市"
        
        theme_input = input("🎭 请选择主题（1-谋杀 2-盗窃 3-绑架 4-谍战，直接回车默认谋杀）：").strip()
        theme_map = {
            "1": Theme.MURDER,
            "2": Theme.THEFT,
            "3": Theme.KIDNAPPING,
            "4": Theme.ESPIONAGE
        }
        theme = theme_map.get(theme_input, Theme.MURDER)
        
        player_input = input("👥 请输入玩家数量（4-10人，直接回车默认6人）：").strip()
        player_count = int(player_input) if player_input.isdigit() else 6
        player_count = max(4, min(10, player_count))
        
        premise = input("📖 请输入故事主线（直接回车使用默认）：").strip()
        if not premise:
            premise = "在一个雷雨交加的夜晚，豪宅中发生了一起离奇的死亡事件..."
        
        print()
        print("✅ 正在生成剧本杀游戏...")
        print()
        
        # 创建生成器并生成剧本
        self.generator = ScriptKillGenerator(theme=theme, player_count=player_count)
        self.current_project = self.generator.generate_full_script(
            title=title,
            setting=setting,
            story_premise=premise
        )
        
        return self.current_project
    
    def display_character_details(self, character_index: int):
        """显示角色详细信息"""
        if not self.current_project:
            print("❌ 请先生成剧本")
            return
        
        characters = self.current_project["characters"]
        if character_index < 0 or character_index >= len(characters):
            print("❌ 无效的角色索引")
            return
        
        char = characters[character_index]
        
        print()
        print("=" * 60)
        print(f"👤 角色详情：{char['name']}")
        print("=" * 60)
        print()
        print(f"🎭 角色类型：{char['role_type']}")
        print()
        print("📖 背景故事：")
        print(f"   {char['background']}")
        print()
        print("🔐 隐藏的秘密：")
        for secret in char["secrets"]:
            print(f"   • {secret}")
        print()
        print(f"🛡️ 不在场证明：{char['alibi']}")
        print()
        print("💬 说话风格：")
        print(f"   {char['speaking_style']}")
        print()
        print("🎯 角色目标：")
        for obj in char["objectives"]:
            print(f"   • {obj}")
        print()
        print("👥 人际关系：")
        for other_name, relationship in char["relationships"].items():
            print(f"   • {other_name}：{relationship}")
        print()
    
    def display_all_characters(self):
        """显示所有角色概览"""
        if not self.current_project:
            print("❌ 请先生成剧本")
            return
        
        print()
        print("=" * 60)
        print("👥 角色一览")
        print("=" * 60)
        print()
        
        characters = self.current_project["characters"]
        for i, char in enumerate(characters):
            print(f"{i+1}. {char['name']} ({char['role_type']})")
            print(f"   背景：{char['background'][:50]}...")
            print()
    
    def display_clue_cards(self):
        """显示所有线索卡"""
        if not self.current_project:
            print("❌ 请先生成剧本")
            return
        
        print()
        print("=" * 60)
        print("🔍 线索卡列表")
        print("=" * 60)
        print()
        
        clue_cards = self.current_project["clue_cards"]
        for i, clue in enumerate(clue_cards):
            damning_mark = "⚠️" if clue["is_damning"] else "  "
            print(f"{damning_mark} {i+1}. {clue['title']}")
            print(f"    位置：{clue['location']}")
            print(f"    描述：{clue['description']}")
            if clue["is_damning"]:
                print(f"    ⚡ 此线索对凶手不利！")
            print()
    
    def display_plot_structure(self):
        """显示情节结构"""
        if not self.current_project:
            print("❌ 请先生成剧本")
            return
        
        print()
        print("=" * 60)
        print("📋 游戏流程")
        print("=" * 60)
        print()
        
        plot_structure = self.current_project["plot_structure"]
        for i, phase in enumerate(plot_structure, 1):
            print(f"第{i}阶段：{phase['timing']}")
            print(f"  内容：{phase['event']}")
            revelation = "★" * phase['revelation_level']
            print(f"  揭示程度：{revelation}")
            print()
    
    def export_to_file(self, filename: str = "剧本杀剧本.json"):
        """导出剧本到文件"""
        if not self.current_project:
            print("❌ 请先生成剧本")
            return
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.current_project, f, ensure_ascii=False, indent=2)
            print(f"✅ 剧本已导出到：{filename}")
        except Exception as e:
            print(f"❌ 导出失败：{e}")
    
    def generate_additional_content(self, content_type: str):
        """生成额外内容"""
        if not self.current_project:
            print("❌ 请先生成剧本")
            return
        
        print()
        print(f"🎨 正在生成额外内容：{content_type}")
        print()
        
        if content_type == "场景描述":
            print("【案发现场】")
            print("一间豪华的书房，空气中弥漫着雪茄的味道...")
            print("书桌上散落着文件，一盏台灯还亮着...")
            print("墙角有一个保险箱，门微微敞开...")
            
        elif content_type == "气氛描写":
            print("【氛围设定】")
            print("背景音乐：低沉、紧张的弦乐")
            print("灯光：昏暗，偶尔有闪电效果")
            print("音效：雷雨声、时钟滴答声")
            
        elif content_type == "主持提示":
            print("【DM主持指南】")
            print("1. 游戏开始前，让每位玩家阅读自己的角色卡")
            print("2. 第一轮让大家自由搜查和交流")
            print("3. 第二轮开始质询环节，每人至少被质询一次")
            print("4. 当关键证据被发现时，适时揭示")


def main():
    """主函数"""
    assistant = ScriptKillAssistant()
    
    while True:
        print()
        print("=" * 60)
        print("🎭 剧本杀创作助手")
        print("=" * 60)
        print()
        print("请选择操作：")
        print()
        print("1. 🚀 开始创作新剧本")
        print("2. 📋 查看所有角色")
        print("3. 👤 查看角色详情")
        print("4. 🔍 查看线索卡")
        print("5. 📖 查看游戏流程")
        print("6. 🎨 生成额外内容")
        print("7. 💾 导出剧本")
        print("8. ❌ 退出")
        print()
        
        choice = input("请输入选项编号（1-8）：").strip()
        
        if choice == "1":
            assistant.interactive_setup()
            
        elif choice == "2":
            assistant.display_all_characters()
            
        elif choice == "3":
            if not assistant.current_project:
                print("❌ 请先生成剧本")
                continue
            
            assistant.display_all_characters()
            idx_input = input("请输入角色编号：").strip()
            if idx_input.isdigit():
                idx = int(idx_input) - 1
                assistant.display_character_details(idx)
            
        elif choice == "4":
            assistant.display_clue_cards()
            
        elif choice == "5":
            assistant.display_plot_structure()
            
        elif choice == "6":
            print()
            print("选择要生成的内容类型：")
            print("1. 场景描述")
            print("2. 气氛描写")
            print("3. 主持提示")
            content_choice = input("请选择（1-3）：").strip()
            content_map = {
                "1": "场景描述",
                "2": "气氛描写",
                "3": "主持提示"
            }
            content_type = content_map.get(content_choice, "场景描述")
            assistant.generate_additional_content(content_type)
            
        elif choice == "7":
            filename = input("请输入导出文件名（默认：剧本杀剧本.json）：").strip()
            if not filename:
                filename = "剧本杀剧本.json"
            assistant.export_to_file(filename)
            
        elif choice == "8":
            print()
            print("👋 感谢使用剧本杀创作助手！")
            print("祝您的剧本杀游戏圆满成功！🎭")
            break
            
        else:
            print("❌ 无效的选项，请重新选择")


if __name__ == "__main__":
    main()
