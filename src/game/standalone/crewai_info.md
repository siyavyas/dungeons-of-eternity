# Dungeons of Eternity 

### Content Generation

To generate new game content using AI:

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Content**:
   ```bash
   cd src/game
   python generate_content.py
   ```

3. **Update Game**: The script will automatically update the HTML file with new content

### AI Integration

The game uses several AI agents:

- **GameAIAgent**: Analyzes game state and provides strategic insights
- **CardDesignerAgent**: Generates balanced cards with appropriate stats
- **EnemyDesignerAgent**: Creates enemies with unique personalities and abilities
- **GameContentGenerator**: Orchestrates all AI agents to create complete game content

## Customization

### Modifying Cards
Edit the card generation in `crewai_integration.py`:
- Add new card types
- Adjust stat ranges
- Create new card effects

### Changing Enemies
Modify enemy templates in `crewai_integration.py`:
- Add new enemy types
- Adjust AI behavior
- Create unique abilities

### Styling
The game uses CSS custom properties for easy theming:
```css
:root {
    --primary-color: #1a0f1a;
    --secondary-color: #2d1b2d;
    --accent-color: #8b4513;
    --gold-color: #ffd700;
    /* ... more variables */
}
```