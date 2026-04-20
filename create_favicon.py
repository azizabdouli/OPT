#!/usr/bin/env python3
"""Créer un favicon.ico simple et l'ajouter à FastAPI"""

from PIL import Image, ImageDraw
import io

# Créer une image 64x64
img = Image.new('RGB', (64, 64), color=(0, 51, 102))  # Bleu foncé
draw = ImageDraw.Draw(img)

# Dessiner un 'A' simple (Assurance)
# Utiliser les coordonnées pour créer un triangle
draw.polygon([(32, 8), (8, 56), (56, 56)], fill=(255, 255, 255))
draw.line([(20, 40), (44, 40)], fill=(0, 51, 102), width=4)

# Sauvegarder
img.save('templates/favicon.ico')
print("✓ favicon.ico créé")
