#!/usr/bin/env python3
"""
Game Launcher for Dungeons of Eternity
This script launches the game and handles content generation.
"""

import os
import sys
import webbrowser
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are available."""
    try:
        import json
        import random
        from dataclasses import dataclass
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        return False

def generate_content():
    """Generate game content using AI."""
    print("🔄 Generating game content...")
    try:
        from generate_content import generate_game_content, update_html_with_content
        result = generate_game_content()
        update_html_with_content()
        print("✅ Content generation successful!")
        return True
    except Exception as e:
        print(f"❌ Content generation failed: {e}")
        return False

def launch_game():
    """Launch the game in the default browser."""
    game_file = Path("standalone/dungeons_of_eternity.html")
    
    if not game_file.exists():
        print("❌ Game file not found. Generating content first...")
        if not generate_content():
            return False
    
    # Get the absolute path
    game_path = game_file.absolute()
    
    print(f"🎮 Launching Dungeons of Eternity...")
    print(f"📁 Game file: {game_path}")
    
    try:
        # Open in default browser
        webbrowser.open(f"file://{game_path}")
        print("✅ Game launched successfully!")
        return True
    except Exception as e:
        print(f"❌ Failed to launch game: {e}")
        print(f"💡 You can manually open: {game_path}")
        return False

def main():
    """Main launcher function."""
    print("🎮 Dungeons of Eternity - Game Launcher")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Please install required dependencies.")
        return
    
    # Check if game file exists
    game_file = Path("standalone/dungeons_of_eternity.html")
    if not game_file.exists():
        print("🔄 Game file not found. Generating content...")
        if not generate_content():
            print("❌ Failed to generate content. Exiting.")
            return
    
    # Launch the game
    if launch_game():
        print("\n🎉 Game is now running in your browser!")
        print("💡 Tips:")
        print("  - Click 'Draw Card' to get cards")
        print("  - Click on cards to play them")
        print("  - Click 'End Turn' when ready")
        print("  - Defeat the enemy to win!")
    else:
        print("❌ Failed to launch game.")

if __name__ == "__main__":
    main()
