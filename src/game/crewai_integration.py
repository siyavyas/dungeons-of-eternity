#!/usr/bin/env python3
"""
CrewAI Integration for Dungeons of Eternity
This module provides AI-powered features for the standalone HTML5 game.
"""

import json
import random
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class Card:
    """Represents a game card with all its properties."""
    id: int
    name: str
    emoji: str
    cost: int
    type: str
    rarity: str
    damage: Optional[int] = None
    healing: Optional[int] = None
    block: Optional[int] = None
    description: str = ""
    flavor_text: str = ""

@dataclass
class Enemy:
    """Represents an AI enemy with personality and behavior."""
    name: str
    emoji: str
    health: int
    max_health: int
    ai_level: str
    personality: str
    description: str
    abilities: List[str]

class GameAIAgent:
    """AI Agent for game decision making and content generation."""
    
    def __init__(self, name: str, role: str, personality: str):
        self.name = name
        self.role = role
        self.personality = personality
        self.decision_history = []
        
    def analyze_game_state(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze the current game state and return insights."""
        player_health = game_state.get('player', {}).get('health', 100)
        enemy_health = game_state.get('enemy', {}).get('health', 100)
        player_mana = game_state.get('player', {}).get('mana', 100)
        player_hand_size = len(game_state.get('player', {}).get('hand', []))
        
        analysis = {
            'player_health_ratio': player_health / 100,
            'enemy_health_ratio': enemy_health / 100,
            'player_mana_ratio': player_mana / 100,
            'player_hand_size': player_hand_size,
            'game_phase': self._determine_game_phase(game_state),
            'risk_assessment': self._assess_risk(game_state),
            'recommended_actions': self._generate_recommendations(game_state)
        }
        
        return analysis
    
    def _determine_game_phase(self, game_state: Dict[str, Any]) -> str:
        """Determine the current phase of the game."""
        player_health = game_state.get('player', {}).get('health', 100)
        enemy_health = game_state.get('enemy', {}).get('health', 100)
        
        if player_health < 30:
            return "critical"
        elif enemy_health < 30:
            return "finishing"
        elif player_health < 60:
            return "defensive"
        else:
            return "normal"
    
    def _assess_risk(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        """Assess the risk level for both player and enemy."""
        player_health = game_state.get('player', {}).get('health', 100)
        enemy_health = game_state.get('enemy', {}).get('health', 100)
        
        return {
            'player_risk': 'high' if player_health < 40 else 'medium' if player_health < 70 else 'low',
            'enemy_risk': 'high' if enemy_health < 40 else 'medium' if enemy_health < 70 else 'low',
            'overall_risk': 'high' if player_health < 30 or enemy_health < 30 else 'medium' if player_health < 60 or enemy_health < 60 else 'low'
        }
    
    def _generate_recommendations(self, game_state: Dict[str, Any]) -> List[str]:
        """Generate strategic recommendations based on game state."""
        recommendations = []
        player_health = game_state.get('player', {}).get('health', 100)
        enemy_health = game_state.get('enemy', {}).get('health', 100)
        player_hand = game_state.get('player', {}).get('hand', [])
        
        if player_health < 50:
            recommendations.append("Focus on healing cards to survive")
        if enemy_health < 40:
            recommendations.append("Use high-damage cards to finish the enemy")
        if len(player_hand) < 3:
            recommendations.append("Draw more cards to increase options")
        if player_health > 80 and enemy_health > 80:
            recommendations.append("Build up your hand and mana for a strong combo")
            
        return recommendations

class CardDesignerAgent:
    """AI Agent for designing new cards and game mechanics."""
    
    def __init__(self):
        self.card_templates = {
            'attack': {
                'common': {'damage_range': (15, 25), 'cost_range': (20, 35)},
                'rare': {'damage_range': (25, 40), 'cost_range': (35, 50)},
                'epic': {'damage_range': (40, 60), 'cost_range': (50, 70)}
            },
            'healing': {
                'common': {'healing_range': (20, 30), 'cost_range': (25, 40)},
                'rare': {'healing_range': (30, 45), 'cost_range': (40, 55)},
                'epic': {'healing_range': (45, 70), 'cost_range': (55, 75)}
            },
            'defense': {
                'common': {'block_range': (15, 25), 'cost_range': (20, 35)},
                'rare': {'block_range': (25, 40), 'cost_range': (35, 50)},
                'epic': {'block_range': (40, 60), 'cost_range': (50, 70)}
            }
        }
    
    def generate_card(self, card_type: str, rarity: str = 'common') -> Card:
        """Generate a new card based on type and rarity."""
        template = self.card_templates[card_type][rarity]
        
        # Card name generation
        names = self._get_card_names(card_type, rarity)
        name = random.choice(names)
        
        # Emoji selection
        emoji = self._get_card_emoji(card_type, rarity)
        
        # Stat generation
        if card_type == 'attack':
            damage = random.randint(*template['damage_range'])
            cost = random.randint(*template['cost_range'])
            return Card(
                id=random.randint(1000, 9999),
                name=name,
                emoji=emoji,
                cost=cost,
                type=card_type,
                rarity=rarity,
                damage=damage,
                description=f"Deals {damage} damage to the enemy",
                flavor_text=self._generate_flavor_text(name, card_type)
            )
        elif card_type == 'healing':
            healing = random.randint(*template['healing_range'])
            cost = random.randint(*template['cost_range'])
            return Card(
                id=random.randint(1000, 9999),
                name=name,
                emoji=emoji,
                cost=cost,
                type=card_type,
                rarity=rarity,
                healing=healing,
                description=f"Restores {healing} health",
                flavor_text=self._generate_flavor_text(name, card_type)
            )
        elif card_type == 'defense':
            block = random.randint(*template['block_range'])
            cost = random.randint(*template['cost_range'])
            return Card(
                id=random.randint(1000, 9999),
                name=name,
                emoji=emoji,
                cost=cost,
                type=card_type,
                rarity=rarity,
                block=block,
                description=f"Gains {block} block",
                flavor_text=self._generate_flavor_text(name, card_type)
            )
    
    def _get_card_names(self, card_type: str, rarity: str) -> List[str]:
        """Get card names based on type and rarity."""
        names = {
            'attack': {
                'common': ['Fireball', 'Slash', 'Punch', 'Kick', 'Stab'],
                'rare': ['Lightning Bolt', 'Ice Spike', 'Shadow Strike', 'Holy Smite', 'Arcane Blast'],
                'epic': ['Dragon Breath', 'Meteor Strike', 'Death Ray', 'Soul Drain', 'Reality Warp']
            },
            'healing': {
                'common': ['Heal', 'Cure', 'Restore', 'Mend', 'Soothe'],
                'rare': ['Greater Heal', 'Divine Light', 'Life Force', 'Regeneration', 'Purify'],
                'epic': ['Resurrection', 'Immortality', 'Divine Grace', 'Eternal Life', 'God\'s Touch']
            },
            'defense': {
                'common': ['Shield', 'Block', 'Guard', 'Protect', 'Defend'],
                'rare': ['Magic Shield', 'Divine Protection', 'Barrier', 'Ward', 'Aegis'],
                'epic': ['Invincibility', 'Divine Shield', 'Reality Barrier', 'God\'s Armor', 'Eternal Guard']
            }
        }
        return names[card_type][rarity]
    
    def _get_card_emoji(self, card_type: str, rarity: str) -> str:
        """Get card emoji based on type and rarity."""
        emojis = {
            'attack': {
                'common': ['⚔️', '🗡️', '🔪', '💥', '🔥'],
                'rare': ['⚡', '❄️', '🌩️', '✨', '🔮'],
                'epic': ['🐉', '☄️', '💀', '👻', '🌀']
            },
            'healing': {
                'common': ['💚', '💙', '💜', '💛', '💖'],
                'rare': ['✨', '🌟', '💫', '⭐', '🌙'],
                'epic': ['👼', '🕊️', '☀️', '🌈', '🎆']
            },
            'defense': {
                'common': ['🛡️', '🛡️', '🛡️', '🛡️', '🛡️'],
                'rare': ['🔮', '✝️', '🛡️', '🛡️', '🛡️'],
                'epic': ['👑', '🛡️', '🛡️', '🛡️', '🛡️']
            }
        }
        return random.choice(emojis[card_type][rarity])
    
    def _generate_flavor_text(self, name: str, card_type: str) -> str:
        """Generate flavor text for cards."""
        flavor_texts = {
            'attack': [
                "The power of destruction flows through this spell.",
                "A devastating blow that leaves no survivors.",
                "The ancient magic of war unleashed.",
                "Death comes swiftly to those who oppose you."
            ],
            'healing': [
                "The gentle touch of life restores all wounds.",
                "Divine energy flows through your veins.",
                "The power of creation heals all ills.",
                "Life itself bends to your will."
            ],
            'defense': [
                "An impenetrable barrier against all harm.",
                "The ancient art of protection perfected.",
                "No weapon can pierce this divine shield.",
                "The power of the gods protects you."
            ]
        }
        return random.choice(flavor_texts[card_type])

class EnemyDesignerAgent:
    """AI Agent for designing enemies and their AI behavior."""
    
    def __init__(self):
        self.enemy_templates = {
            'dragon': {
                'name': 'Ancient Dragon',
                'emoji': '🐉',
                'health': 120,
                'ai_level': 'expert',
                'personality': 'aggressive',
                'description': 'A fearsome dragon that has lived for centuries',
                'abilities': ['Fire Breath', 'Wing Buffet', 'Tail Swipe']
            },
            'skeleton': {
                'name': 'Skeleton Warrior',
                'emoji': '💀',
                'health': 80,
                'ai_level': 'strategic',
                'personality': 'balanced',
                'description': 'An undead warrior with centuries of combat experience',
                'abilities': ['Bone Throw', 'Sword Slash', 'Dark Magic']
            },
            'goblin': {
                'name': 'Goblin Shaman',
                'emoji': '👹',
                'health': 90,
                'ai_level': 'strategic',
                'personality': 'defensive',
                'description': 'A cunning goblin who uses dark magic',
                'abilities': ['Poison Dart', 'Healing Spell', 'Summon Minions']
            }
        }
    
    def generate_enemy(self, enemy_type: str = None) -> Enemy:
        """Generate a new enemy."""
        if enemy_type is None:
            enemy_type = random.choice(list(self.enemy_templates.keys()))
        
        template = self.enemy_templates[enemy_type]
        
        return Enemy(
            name=template['name'],
            emoji=template['emoji'],
            health=template['health'],
            max_health=template['health'],
            ai_level=template['ai_level'],
            personality=template['personality'],
            description=template['description'],
            abilities=template['abilities']
        )

class GameContentGenerator:
    """Main class for generating game content using AI agents."""
    
    def __init__(self):
        self.card_designer = CardDesignerAgent()
        self.enemy_designer = EnemyDesignerAgent()
        self.game_ai = GameAIAgent("GameMaster", "strategist", "balanced")
        
    def generate_card_deck(self, size: int = 20) -> List[Card]:
        """Generate a complete deck of cards."""
        deck = []
        card_types = ['attack', 'healing', 'defense']
        rarities = ['common', 'rare', 'epic']
        
        # Ensure balanced distribution
        for card_type in card_types:
            for rarity in rarities:
                count = size // (len(card_types) * len(rarities))
                for _ in range(count):
                    deck.append(self.card_designer.generate_card(card_type, rarity))
        
        # Fill remaining slots
        while len(deck) < size:
            card_type = random.choice(card_types)
            rarity = random.choice(rarities)
            deck.append(self.card_designer.generate_card(card_type, rarity))
        
        return deck
    
    def generate_enemy_roster(self, count: int = 5) -> List[Enemy]:
        """Generate a roster of enemies."""
        enemies = []
        enemy_types = list(self.enemy_designer.enemy_templates.keys())
        
        for _ in range(count):
            enemy_type = random.choice(enemy_types)
            enemies.append(self.enemy_designer.generate_enemy(enemy_type))
        
        return enemies
    
    def analyze_game_state(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze the current game state and provide insights."""
        return self.game_ai.analyze_game_state(game_state)
    
    def generate_game_content_json(self) -> str:
        """Generate complete game content as JSON."""
        deck = self.generate_card_deck(30)
        enemies = self.generate_enemy_roster(8)
        
        content = {
            'cards': [self._card_to_dict(card) for card in deck],
            'enemies': [self._enemy_to_dict(enemy) for enemy in enemies],
            'generated_at': datetime.now().isoformat(),
            'version': '1.0.0'
        }
        
        return json.dumps(content, indent=2)
    
    def _card_to_dict(self, card: Card) -> Dict[str, Any]:
        """Convert Card object to dictionary."""
        return {
            'id': card.id,
            'name': card.name,
            'emoji': card.emoji,
            'cost': card.cost,
            'type': card.type,
            'rarity': card.rarity,
            'damage': card.damage,
            'healing': card.healing,
            'block': card.block,
            'description': card.description,
            'flavor_text': card.flavor_text
        }
    
    def _enemy_to_dict(self, enemy: Enemy) -> Dict[str, Any]:
        """Convert Enemy object to dictionary."""
        return {
            'name': enemy.name,
            'emoji': enemy.emoji,
            'health': enemy.health,
            'max_health': enemy.max_health,
            'ai_level': enemy.ai_level,
            'personality': enemy.personality,
            'description': enemy.description,
            'abilities': enemy.abilities
        }

def main():
    """Main function to demonstrate the AI integration."""
    print("🎮 Dungeons of Eternity - AI Content Generator")
    print("=" * 50)
    
    generator = GameContentGenerator()
    
    # Generate game content
    print("\n🃏 Generating card deck...")
    deck = generator.generate_card_deck(20)
    print(f"Generated {len(deck)} cards")
    
    print("\n👹 Generating enemy roster...")
    enemies = generator.generate_enemy_roster(5)
    print(f"Generated {len(enemies)} enemies")
    
    # Save to JSON file
    content_json = generator.generate_game_content_json()
    with open('game_content.json', 'w') as f:
        f.write(content_json)
    
    print("\n✅ Game content saved to 'game_content.json'")
    
    # Display sample content
    print("\n📋 Sample Cards:")
    for card in deck[:3]:
        print(f"  {card.emoji} {card.name} ({card.rarity}) - Cost: {card.cost}")
        if card.damage:
            print(f"    Damage: {card.damage}")
        if card.healing:
            print(f"    Healing: {card.healing}")
        if card.block:
            print(f"    Block: {card.block}")
    
    print("\n👹 Sample Enemies:")
    for enemy in enemies[:2]:
        print(f"  {enemy.emoji} {enemy.name} - {enemy.description}")
        print(f"    Health: {enemy.health}, AI: {enemy.ai_level}, Personality: {enemy.personality}")

if __name__ == "__main__":
    main()
