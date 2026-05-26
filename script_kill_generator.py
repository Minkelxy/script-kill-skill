"""
剧本杀创作助手核心模块

提供剧本杀游戏创作的核心功能：
- 角色生成和管理
- 情节设计和构建
- 线索卡和证据系统
- 游戏流程控制
- 结局设计
"""

import random
import json
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from enum import Enum


class RoleType(Enum):
    """角色类型枚举"""
    KILLER = "凶手"              # 真正的凶手
    DETECTIVE = "侦探"           # 调查者
    SUSPECT = "嫌疑人"           # 被怀疑的对象
    WITNESS = "证人"            # 目击者
    VICTIM = "受害者"            # 死者
    ACCOMPLICE = "帮凶"         # 凶手的帮凶
    SECRET_KEEPER = "知情者"     # 知道部分真相的人


class Theme(Enum):
    """剧本主题"""
    MURDER = "谋杀"
    THEFT = "盗窃"
    KIDNAPPING = "绑架"
    ESPIONAGE = "谍战"
    SUPERNATURAL = "灵异"
    SCI_FI = "科幻"
    HISTORICAL = "历史"
    CONTEMPORARY = "现代"


@dataclass
class Character:
    """角色类"""
    name: str
    role_type: RoleType
    background: str
    secrets: List[str] = field(default_factory=list)
    alibi: str = ""
    relationships: Dict[str, str] = field(default_factory=dict)
    evidence_items: List[str] = field(default_factory=list)
    speaking_style: str = ""
    objectives: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "role_type": self.role_type.value,
            "background": self.background,
            "secrets": self.secrets,
            "alibi": self.alibi,
            "relationships": self.relationships,
            "evidence_items": self.evidence_items,
            "speaking_style": self.speaking_style,
            "objectives": self.objectives
        }


@dataclass
class ClueCard:
    """线索卡类"""
    title: str
    description: str
    location: str
    is_damning: bool = False  # 是否对凶手不利
    found_by: Optional[str] = None
    credibility: str = "可信"  # 可信、存疑、伪造
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "description": self.description,
            "location": self.location,
            "is_damning": self.is_damning,
            "found_by": self.found_by,
            "credibility": self.credibility
        }


@dataclass
class PlotPoint:
    """情节点"""
    timing: str  # 时间点
    event: str
    participants: List[str]
    revelation_level: int = 0  # 揭示程度 0-3
    evidence_linked: List[str] = field(default_factory=list)


class ScriptKillGenerator:
    """剧本杀生成器主类"""
    
    def __init__(self, theme: Theme = Theme.MURDER, player_count: int = 6):
        self.theme = theme
        self.player_count = player_count
        self.characters: List[Character] = []
        self.clue_cards: List[ClueCard] = []
        self.plot_points: List[PlotPoint] = []
        self.killer_identity: Optional[str] = None
        
    def generate_characters(
        self,
        setting: str = "现代都市",
        story_premise: str = ""
    ) -> List[Character]:
        """生成角色列表"""
        templates = self._get_character_templates()
        random.shuffle(templates)
        
        selected_templates = templates[:self.player_count]
        
        role_distribution = self._assign_roles()
        
        for i, template in enumerate(selected_templates):
            role_type = role_distribution[i]
            character = self._create_character(
                template,
                role_type,
                setting,
                story_premise
            )
            self.characters.append(character)
            
            if role_type == RoleType.KILLER:
                self.killer_identity = character.name
        
        self._establish_relationships()
        return self.characters
    
    def _get_character_templates(self) -> List[Dict[str, Any]]:
        """获取角色模板"""
        return [
            {
                "name_prefix": ["李", "王", "张", "刘", "陈", "赵", "孙", "周"],
                "name_suffix": ["明", "华", "伟", "强", "芳", "丽", "静", "敏"],
                "profession": "企业高管",
                "trait": "精明能干，野心勃勃",
                "secret_theme": "商业阴谋"
            },
            {
                "name_prefix": ["李", "王", "张", "刘", "陈", "赵", "孙", "周"],
                "name_suffix": ["峰", "涛", "磊", "鹏", "琳", "雪", "婷", "颖"],
                "profession": "医生",
                "trait": "冷静专业，善于观察",
                "secret_theme": "医疗事故"
            },
            {
                "name_prefix": ["李", "王", "张", "刘", "陈", "赵", "孙", "周"],
                "name_suffix": ["杰", "超", "凯", "宇", "妍", "玲", "娜", "萍"],
                "profession": "律师",
                "trait": "能言善辩，注重逻辑",
                "secret_theme": "伪证案件"
            },
            {
                "name_prefix": ["李", "王", "张", "刘", "陈", "赵", "孙", "周"],
                "name_suffix": ["豪", "帅", "龙", "飞", "霞", "云", "秀", "英"],
                "profession": "艺术家",
                "trait": "感性浪漫，想象丰富",
                "secret_theme": "艺术骗局"
            },
            {
                "name_prefix": ["李", "王", "张", "刘", "陈", "赵", "孙", "周"],
                "name_suffix": ["浩", "文", "博", "辉", "梅", "兰", "竹", "菊"],
                "profession": "教授",
                "trait": "学识渊博，思维缜密",
                "secret_theme": "学术腐败"
            },
            {
                "name_prefix": ["李", "王", "张", "刘", "陈", "赵", "孙", "周"],
                "name_suffix": ["志", "勇", "健", "康", "凤", "莲", "桂", "珍"],
                "profession": "记者",
                "trait": "好奇心强，追求真相",
                "secret_theme": "新闻敲诈"
            },
            {
                "name_prefix": ["李", "王", "张", "刘", "陈", "赵", "孙", "周"],
                "name_suffix": ["刚", "毅", "坚", "强", "花", "芬", "芳", "香"],
                "profession": "商人",
                "trait": "圆滑世故，善于交际",
                "secret_theme": "走私交易"
            },
            {
                "name_prefix": ["李", "王", "张", "刘", "陈", "赵", "孙", "周"],
                "name_suffix": ["峰", "峻", "嵘", "岩", "燕", "雁", "鸾", "鹂"],
                "profession": "警察",
                "trait": "正义凛然，纪律性强",
                "secret_theme": "滥用职权"
            }
        ]
    
    def _assign_roles(self) -> List[RoleType]:
        """分配角色类型"""
        base_roles = [
            RoleType.KILLER,
            RoleType.DETECTIVE,
            RoleType.SUSPECT,
            RoleType.SUSPECT,
            RoleType.WITNESS,
            RoleType.SECRET_KEEPER
        ]
        
        if self.player_count > 6:
            base_roles.append(RoleType.ACCOMPLICE)
        if self.player_count > 7:
            base_roles.append(RoleType.SUSPECT)
            
        return base_roles
    
    def _create_character(
        self,
        template: Dict[str, Any],
        role_type: RoleType,
        setting: str,
        story_premise: str
    ) -> Character:
        """创建单个角色"""
        first_name = random.choice(template["name_prefix"])
        last_name = random.choice(template["name_suffix"])
        name = f"{first_name}{last_name}"
        
        background = self._generate_background(
            template,
            role_type,
            setting,
            story_premise
        )
        
        secrets = self._generate_secrets(template, role_type, story_premise)
        alibi = self._generate_alibi(role_type, story_premise)
        speaking_style = self._generate_speaking_style(template, role_type)
        objectives = self._generate_objectives(role_type)
        
        return Character(
            name=name,
            role_type=role_type,
            background=background,
            secrets=secrets,
            alibi=alibi,
            speaking_style=speaking_style,
            objectives=objectives
        )
    
    def _generate_background(
        self,
        template: Dict[str, Any],
        role_type: RoleType,
        setting: str,
        story_premise: str
    ) -> str:
        """生成角色背景"""
        name = f"{template['name_prefix'][0]}{template['name_suffix'][0]}"
        profession = template["profession"]
        trait = template["trait"]
        
        backgrounds = {
            RoleType.KILLER: f"{name}是一位{profession}，为人{trait}。在别人眼中，{name}是一个成功人士，但只有少数人知道，{name}背后隐藏着一个惊天的秘密...",
            RoleType.DETECTIVE: f"{name}是一位经验丰富的{profession}，凭借出色的能力和敏锐的直觉，多次破解疑难案件。{name}总是能够从细节中发现真相。",
            RoleType.SUSPECT: f"{name}与受害者有着千丝万缕的联系。作为一名{profession}，{name}有着自己的苦衷和秘密。",
            RoleType.WITNESS: f"{name}曾经目睹了一些不该看到的事情。{name}是一名{profession}，性格{trait}。",
            RoleType.ACCOMPLICE: f"{name}与凶手是旧识，虽然知道一些内幕，但出于某种原因选择了沉默。",
            RoleType.SECRET_KEEPER: f"{name}知道事件的真相，但因为某些原因一直保持沉默。{name}曾经是{profession}。"
        }
        
        return backgrounds.get(role_type, f"{name}是一位{profession}，在事件中扮演着重要角色。")
    
    def _generate_secrets(
        self,
        template: Dict[str, Any],
        role_type: RoleType,
        story_premise: str
    ) -> List[str]:
        """生成秘密"""
        secrets = []
        
        if role_type == RoleType.KILLER:
            secrets = [
                "隐藏了关键证据",
                "与受害者有利益冲突",
                "案发时间有不在场证明的漏洞"
            ]
        elif role_type == RoleType.SUSPECT:
            secrets = [
                "有作案的动机但没有实施",
                "隐瞒了与受害者的关系",
                "知道一些可疑的线索"
            ]
        elif role_type == RoleType.WITNESS:
            secrets = [
                "看到了一些关键场景",
                "听到了可疑的对话",
                "发现了一些异常"
            ]
            
        return secrets
    
    def _generate_alibi(self, role_type: RoleType, story_premise: str) -> str:
        """生成不在场证明"""
        alibis = {
            RoleType.KILLER: "声称在案发时独自待在房间里，但时间线存在漏洞",
            RoleType.DETECTIVE: "案发时正在调查另一条线索，有人可以作证",
            RoleType.SUSPECT: "声称与朋友在一起，但朋友已经失联",
            RoleType.WITNESS: "案发时恰好经过现场附近",
            RoleType.ACCOMPLICE: "与凶手在一起，可以提供假证词",
            RoleType.SECRET_KEEPER: "在图书馆查阅资料，有借阅记录"
        }
        
        return alibis.get(role_type, "声称不知道发生了什么")
    
    def _generate_speaking_style(
        self,
        template: Dict[str, Any],
        role_type: RoleType
    ) -> str:
        """生成说话风格"""
        styles = {
            RoleType.KILLER: "说话谨慎，经常回避问题，可能会说谎",
            RoleType.DETECTIVE: "善于提问，观察仔细，经常追问细节",
            RoleType.SUSPECT: "紧张时会结巴，刻意回避某些话题",
            RoleType.WITNESS: "记忆模糊，说话犹豫，不太确定自己看到的是否重要",
            RoleType.ACCOMPLICE: "与凶手保持一致，有时会露出破绽",
            RoleType.SECRET_KEEPER: "说话欲言又止，暗示很多但不直说"
        }
        
        return styles.get(role_type, "正常说话，略有紧张")
    
    def _generate_objectives(self, role_type: RoleType) -> List[str]:
        """生成角色目标"""
        objectives = {
            RoleType.KILLER: [
                "隐藏自己的真实身份",
                "误导其他玩家的调查方向",
                "嫁祸给其他嫌疑人"
            ],
            RoleType.DETECTIVE: [
                "找出真凶",
                "收集所有关键证据",
                "还原案件真相"
            ],
            RoleType.SUSPECT: [
                "证明自己的清白",
                "找出真正的凶手",
                "隐藏自己的秘密"
            ],
            RoleType.WITNESS: [
                "回忆更多细节",
                "决定是否透露全部真相",
                "帮助找出真凶"
            ],
            RoleType.ACCOMPLICE: [
                "帮助凶手脱罪",
                "在适当时机转移嫌疑",
                "保护凶手的秘密"
            ],
            RoleType.SECRET_KEEPER: [
                "决定何时透露真相",
                "保护某个人的秘密",
                "观察局势发展"
            ]
        }
        
        return objectives.get(role_type, ["参与游戏，融入剧情"])
    
    def _establish_relationships(self):
        """建立角色关系网络"""
        for i, char in enumerate(self.characters):
            for j, other_char in enumerate(self.characters):
                if i != j:
                    relationship_types = [
                        "朋友", "同事", "竞争对手", "亲戚",
                        "师生", "邻居", "旧识", "商业伙伴"
                    ]
                    rel = random.choice(relationship_types)
                    char.relationships[other_char.name] = rel
    
    def generate_clue_cards(
        self,
        num_cards: int = 12
    ) -> List[ClueCard]:
        """生成线索卡"""
        clue_templates = [
            {
                "title": "沾血的信封",
                "description": "一封被血迹污染的信件，内容模糊不清",
                "location": "死者的书房",
                "is_damning": True
            },
            {
                "title": "可疑的转账记录",
                "description": "显示案发前有大额资金流动",
                "location": "死者的电脑",
                "is_damning": True
            },
            {
                "title": "损坏的手表",
                "description": "指针停在11:45，可能是案发时间",
                "location": "现场地板上",
                "is_damning": False
            },
            {
                "title": "神秘的钥匙",
                "description": "一把不知通往何处的钥匙",
                "location": "死者的口袋",
                "is_damning": False
            },
            {
                "title": "撕毁的照片",
                "description": "一家人的合照，但有人的脸被撕掉了",
                "location": "垃圾桶",
                "is_damning": False
            },
            {
                "title": "医药箱",
                "description": "里面有急救药品和使用过的绷带",
                "location": "客厅柜子",
                "is_damning": False
            },
            {
                "title": "通话记录",
                "description": "案发当天有多个未接来电",
                "location": "死者的手机",
                "is_damning": True
            },
            {
                "title": "奇怪的留言",
                "description": "录音留言：'你必须为此付出代价...'",
                "location": "答录机",
                "is_damning": False
            },
            {
                "title": "神秘的文件",
                "description": "一份被烧毁一半的合同",
                "location": "壁炉里",
                "is_damning": True
            },
            {
                "title": "高档手表",
                "description": "一只价值不菲的手表，表带上有抓痕",
                "location": "卧室梳妆台",
                "is_damning": False
            },
            {
                "title": "日记本",
                "description": "死者的私人日记，记录了最近的烦恼",
                "location": "书桌抽屉",
                "is_damning": False
            },
            {
                "title": "指纹样本",
                "description": "在门把手上发现了不属于自己的指纹",
                "location": "大门把手",
                "is_damning": True
            },
            {
                "title": "酒杯碎片",
                "description": "地上散落的酒杯碎片，似乎是打斗中摔碎的",
                "location": "餐厅地板",
                "is_damning": False
            },
            {
                "title": "神秘纸条",
                "description": "写着'午夜见'的纸条",
                "location": "死者的口袋里",
                "is_damning": False
            },
            {
                "title": "保险柜钥匙",
                "description": "一把小型的保险柜钥匙",
                "location": "书房桌上",
                "is_damning": True
            }
        ]
        
        selected = random.sample(clue_templates, min(num_cards, len(clue_templates)))
        
        for clue_data in selected:
            clue = ClueCard(**clue_data)
            self.clue_cards.append(clue)
        
        return self.clue_cards
    
    def design_plot_structure(
        self,
        game_phases: int = 4
    ) -> List[PlotPoint]:
        """设计情节结构"""
        phases = [
            {
                "timing": "开场介绍",
                "event": "各角色自我介绍，建立背景",
                "revelation_level": 0
            },
            {
                "timing": "第一轮调查",
                "event": "搜查现场，发现初步线索",
                "revelation_level": 1
            },
            {
                "timing": "第二轮质询",
                "event": "玩家互相质询，建立嫌疑",
                "revelation_level": 2
            },
            {
                "timing": "高潮揭露",
                "event": "关键证据出现，真相逐渐浮出水面",
                "revelation_level": 3
            }
        ]
        
        for phase in phases[:game_phases]:
            plot_point = PlotPoint(
                timing=phase["timing"],
                event=phase["event"],
                participants=[char.name for char in self.characters],
                revelation_level=phase["revelation_level"]
            )
            self.plot_points.append(plot_point)
        
        return self.plot_points
    
    def generate_full_script(
        self,
        title: str,
        setting: str,
        story_premise: str
    ) -> Dict[str, Any]:
        """生成完整剧本"""
        self.generate_characters(setting, story_premise)
        self.generate_clue_cards()
        self.design_plot_structure()
        
        return {
            "title": title,
            "theme": self.theme.value,
            "setting": setting,
            "premise": story_premise,
            "characters": [char.to_dict() for char in self.characters],
            "clue_cards": [clue.to_dict() for clue in self.clue_cards],
            "plot_structure": [
                {
                    "timing": pp.timing,
                    "event": pp.event,
                    "revelation_level": pp.revelation_level
                }
                for pp in self.plot_points
            ],
            "game_info": {
                "recommended_players": self.player_count,
                "estimated_duration": "3-4小时",
                "difficulty": "中等"
            }
        }


def create_script_kill_assistant():
    """创建剧本杀助手实例"""
    return ScriptKillGenerator()
