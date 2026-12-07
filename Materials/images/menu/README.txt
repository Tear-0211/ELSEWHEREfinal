ELSEWHERE original menu text extraction

Four transparent PNG crops extracted from the user's original reference image:
- new_game.png
- load_game.png
- settings.png
- exit.png

These are raster images, not installable font files. Their glyph shapes and worn texture come from the original flattened artwork.
The original image had New Game highlighted and the other three items dimmed. In Pygame, use each PNG's alpha channel as a mask and tint it to a uniform grey for idle state or warm white for hover state. Add a separate red glow/line behind the hovered item.
