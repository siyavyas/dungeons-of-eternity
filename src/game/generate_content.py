#!/usr/bin/env python3
"""
Content Generation Script for Dungeons of Eternity
This script uses the CrewAI integration to generate game content.
"""

import json
import os
import sys
from pathlib import Path

# Add the current directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from crewai_integration import GameContentGenerator

def generate_game_content():
    """Generate all game content and save it to files."""
    print("🎮 Dungeons of Eternity - Content Generation")
    print("=" * 50)
    
    # Initialize the content generator
    generator = GameContentGenerator()
    
    # Generate content
    print("\n🃏 Generating card deck...")
    deck = generator.generate_card_deck(30)
    
    print("👹 Generating enemy roster...")
    enemies = generator.generate_enemy_roster(8)
    
    # Create output directory
    output_dir = Path("standalone/assets")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Save cards to JSON
    cards_file = output_dir / "cards.json"
    cards_data = [generator._card_to_dict(card) for card in deck]
    with open(cards_file, 'w') as f:
        json.dump(cards_data, f, indent=2)
    print(f"✅ Cards saved to {cards_file}")
    
    # Save enemies to JSON
    enemies_file = output_dir / "enemies.json"
    enemies_data = [generator._enemy_to_dict(enemy) for enemy in enemies]
    with open(enemies_file, 'w') as f:
        json.dump(enemies_data, f, indent=2)
    print(f"✅ Enemies saved to {enemies_file}")
    
    # Generate complete game content
    game_content_file = output_dir / "game_content.json"
    content_json = generator.generate_game_content_json()
    with open(game_content_file, 'w') as f:
        f.write(content_json)
    print(f"✅ Complete game content saved to {game_content_file}")
    
    # Display summary
    print(f"\n📊 Content Generation Summary:")
    print(f"  Cards generated: {len(deck)}")
    print(f"  Enemies generated: {len(enemies)}")
    print(f"  Files created: 3")
    
    # Display sample content
    print(f"\n📋 Sample Cards:")
    for card in deck[:3]:
        print(f"  {card.emoji} {card.name} ({card.rarity}) - Cost: {card.cost}")
        if card.damage:
            print(f"    Damage: {card.damage}")
        if card.healing:
            print(f"    Healing: {card.healing}")
        if card.block:
            print(f"    Block: {card.block}")
    
    print(f"\n👹 Sample Enemies:")
    for enemy in enemies[:2]:
        print(f"  {enemy.emoji} {enemy.name} - {enemy.description}")
        print(f"    Health: {enemy.health}, AI: {enemy.ai_level}, Personality: {enemy.personality}")
    
    return {
        'cards': cards_data,
        'enemies': enemies_data,
        'files_created': [str(cards_file), str(enemies_file), str(game_content_file)]
    }

def update_html_with_content():
    """Update the HTML file with the generated content."""
    print("\n🔄 Updating HTML file with generated content...")
    
    # Read the generated content
    content_file = Path("standalone/assets/game_content.json")
    if not content_file.exists():
        print("❌ Game content file not found. Please run content generation first.")
        return
    
    with open(content_file, 'r') as f:
        content = json.load(f)
    
    # Read the HTML file
    html_file = Path("standalone/dungeons_of_eternity.html")
    if not html_file.exists():
        print("❌ HTML file not found.")
        return
    
    with open(html_file, 'r') as f:
        html_content = f.read()
    
    # Update the deck in the HTML
    cards_json = json.dumps(content['cards'], indent=2)
    
    # Find and replace the deck definition
    start_marker = "deck: ["
    end_marker = "],"
    
    start_pos = html_content.find(start_marker)
    if start_pos != -1:
        end_pos = html_content.find(end_marker, start_pos)
        if end_pos != -1:
            # Create new deck definition
            new_deck = "deck: " + cards_json + ","
            html_content = html_content[:start_pos] + new_deck + html_content[end_pos + len(end_marker):]
    
    # Write the updated HTML
    with open(html_file, 'w') as f:
        f.write(html_content)
    
    print(f"✅ HTML file updated with {len(content['cards'])} cards")

if __name__ == "__main__":
    # Generate content
    result = generate_game_content()
    
    # Update HTML file
    update_html_with_content()
    
    print("\n🎉 Content generation complete!")
    print("You can now open 'standalone/dungeons_of_eternity.html' in your browser to play the game.")
