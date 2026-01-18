#!/usr/bin/env python3
"""
WCAI Lab Hero Image - 4 Quadrant Version
Clear visual representation of 4 research areas:
- Underwater Communication (수중통신)
- Artificial Intelligence (인공지능)
- Wireless Communication (무선통신)
- Maritime/Fishery ICT (해양수산 ICT)
"""

from PIL import Image, ImageDraw, ImageFont
import math
import os

# Canvas dimensions
WIDTH = 800
HEIGHT = 800

# Color palette
COLORS = {
    # Background colors for quadrants
    'underwater_bg': (15, 45, 75),      # Deep ocean blue
    'ai_bg': (25, 35, 55),              # Dark tech blue
    'wireless_bg': (20, 50, 80),        # Sky-ocean blue
    'maritime_bg': (15, 55, 70),        # Teal ocean

    # Accent colors
    'cyan': (80, 200, 220),
    'teal': (45, 170, 190),
    'amber': (255, 180, 80),
    'orange': (255, 140, 60),
    'light_blue': (120, 180, 220),
    'green': (80, 200, 140),
    'white': (255, 255, 255),
    'light_gray': (200, 210, 220),

    # Divider
    'divider': (60, 90, 120),
}

def draw_gradient_quadrant(draw, x1, y1, x2, y2, color1, color2, direction='vertical'):
    """Draw gradient background for a quadrant"""
    if direction == 'vertical':
        for y in range(y1, y2):
            ratio = (y - y1) / (y2 - y1)
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            draw.line([(x1, y), (x2, y)], fill=(r, g, b))
    else:
        for x in range(x1, x2):
            ratio = (x - x1) / (x2 - x1)
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            draw.line([(x, y1), (x, y2)], fill=(r, g, b))

def draw_underwater_communication(draw, x_offset, y_offset, size):
    """Draw underwater communication visualization - Top Left"""
    cx, cy = x_offset + size // 2, y_offset + size // 2

    # Sound waves (sonar)
    for i in range(6):
        radius = 40 + i * 30
        alpha = 255 - i * 35
        color = (COLORS['cyan'][0], COLORS['cyan'][1], COLORS['cyan'][2])
        # Draw arc segments
        for angle in range(-60, 61, 10):
            start = angle - 5
            end = angle + 5
            bbox = [cx - radius, cy - 20 - radius, cx + radius, cy - 20 + radius]
            draw.arc(bbox, start + 180, end + 180, fill=color, width=2)

    # Underwater sensor/transmitter
    draw.ellipse([cx - 25, cy + 60, cx + 25, cy + 100], fill=COLORS['teal'], outline=COLORS['cyan'], width=2)
    draw.ellipse([cx - 15, cy + 70, cx + 15, cy + 90], fill=COLORS['cyan'])

    # Antenna
    draw.line([cx, cy + 60, cx, cy + 30], fill=COLORS['cyan'], width=3)
    draw.ellipse([cx - 6, cy + 24, cx + 6, cy + 36], fill=COLORS['amber'])

    # Bubbles
    bubble_positions = [(cx - 60, cy + 40), (cx + 70, cy + 60), (cx - 40, cy - 30),
                        (cx + 50, cy + 20), (cx - 80, cy + 80)]
    for bx, by in bubble_positions:
        size_b = 4 + (bx % 5)
        draw.ellipse([bx - size_b, by - size_b, bx + size_b, by + size_b],
                     outline=COLORS['light_blue'], width=1)

    # Seabed suggestion
    for x in range(x_offset + 20, x_offset + size - 20, 8):
        y = y_offset + size - 30 + math.sin(x * 0.05) * 5
        draw.ellipse([x - 2, y - 2, x + 2, y + 2], fill=COLORS['teal'])

def draw_artificial_intelligence(draw, x_offset, y_offset, size):
    """Draw AI/Neural Network visualization - Top Right"""
    cx, cy = x_offset + size // 2, y_offset + size // 2

    # Neural network layers
    layers = [
        [(cx - 100, cy - 80), (cx - 100, cy - 20), (cx - 100, cy + 40), (cx - 100, cy + 100)],
        [(cx - 30, cy - 100), (cx - 30, cy - 40), (cx - 30, cy + 20), (cx - 30, cy + 80)],
        [(cx + 40, cy - 80), (cx + 40, cy - 20), (cx + 40, cy + 40), (cx + 40, cy + 100)],
        [(cx + 110, cy - 50), (cx + 110, cy + 10), (cx + 110, cy + 70)],
    ]

    # Draw connections first
    for i in range(len(layers) - 1):
        for node1 in layers[i]:
            for node2 in layers[i + 1]:
                draw.line([node1, node2], fill=COLORS['teal'], width=1)

    # Draw nodes
    for layer_idx, layer in enumerate(layers):
        for node in layer:
            # Outer glow
            draw.ellipse([node[0] - 14, node[1] - 14, node[0] + 14, node[1] + 14],
                         fill=COLORS['teal'])
            # Inner node
            if layer_idx == len(layers) - 1:
                draw.ellipse([node[0] - 10, node[1] - 10, node[0] + 10, node[1] + 10],
                             fill=COLORS['amber'])
            else:
                draw.ellipse([node[0] - 10, node[1] - 10, node[0] + 10, node[1] + 10],
                             fill=COLORS['cyan'])
            # Highlight
            draw.ellipse([node[0] - 4, node[1] - 4, node[0] + 4, node[1] + 4],
                         fill=COLORS['white'])

    # Brain outline suggestion
    draw.arc([cx - 130, cy - 120, cx + 130, cy + 120], 200, 340, fill=COLORS['light_blue'], width=2)

def draw_wireless_communication(draw, x_offset, y_offset, size):
    """Draw wireless communication visualization - Bottom Left"""
    cx, cy = x_offset + size // 2, y_offset + size // 2

    # Cell tower
    tower_x = cx - 60
    tower_y_base = cy + 100
    tower_y_top = cy - 60

    # Tower structure
    draw.polygon([(tower_x - 20, tower_y_base), (tower_x + 20, tower_y_base),
                  (tower_x + 8, tower_y_top), (tower_x - 8, tower_y_top)],
                 fill=COLORS['light_gray'], outline=COLORS['cyan'], width=2)

    # Cross beams
    for y in range(tower_y_top + 30, tower_y_base, 30):
        w = 8 + (y - tower_y_top) // 10
        draw.line([tower_x - w, y, tower_x + w, y], fill=COLORS['cyan'], width=2)

    # Antenna
    draw.rectangle([tower_x - 3, tower_y_top - 30, tower_x + 3, tower_y_top], fill=COLORS['amber'])
    draw.ellipse([tower_x - 8, tower_y_top - 38, tower_x + 8, tower_y_top - 22], fill=COLORS['orange'])

    # Radio waves from tower
    for i in range(5):
        radius = 30 + i * 25
        color = COLORS['cyan']
        # Right side waves
        bbox = [tower_x - radius, tower_y_top - 20 - radius, tower_x + radius, tower_y_top - 20 + radius]
        draw.arc(bbox, -60, 60, fill=color, width=2)

    # Mobile device / receiver
    rx, ry = cx + 80, cy + 30
    draw.rounded_rectangle([rx - 20, ry - 35, rx + 20, ry + 35], radius=5,
                           fill=COLORS['ai_bg'], outline=COLORS['cyan'], width=2)
    draw.rounded_rectangle([rx - 15, ry - 25, rx + 15, ry + 20], radius=3, fill=COLORS['teal'])

    # Signal bars on device
    for i in range(4):
        h = 8 + i * 5
        draw.rectangle([rx - 10 + i * 7, ry + 25 - h, rx - 5 + i * 7, ry + 25], fill=COLORS['amber'])

    # Data transmission dots
    for i in range(5):
        dx = tower_x + 40 + i * 25
        dy = tower_y_top - 10 + i * 15
        draw.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=COLORS['amber'])

def draw_maritime_ict(draw, x_offset, y_offset, size):
    """Draw Maritime/Fishery ICT visualization - Bottom Right"""
    cx, cy = x_offset + size // 2, y_offset + size // 2

    # Fishing boat silhouette
    boat_cx, boat_cy = cx, cy - 40
    # Hull
    draw.polygon([(boat_cx - 70, boat_cy + 20), (boat_cx + 70, boat_cy + 20),
                  (boat_cx + 50, boat_cy + 45), (boat_cx - 50, boat_cy + 45)],
                 fill=COLORS['light_gray'], outline=COLORS['cyan'], width=2)
    # Cabin
    draw.rectangle([boat_cx - 25, boat_cy - 20, boat_cx + 15, boat_cy + 20],
                   fill=COLORS['teal'], outline=COLORS['cyan'], width=2)
    # Mast
    draw.line([boat_cx + 35, boat_cy + 15, boat_cx + 35, boat_cy - 50], fill=COLORS['light_gray'], width=3)
    # Antenna
    draw.line([boat_cx + 35, boat_cy - 50, boat_cx + 35, boat_cy - 70], fill=COLORS['amber'], width=2)
    draw.ellipse([boat_cx + 30, boat_cy - 78, boat_cx + 40, boat_cy - 68], fill=COLORS['orange'])

    # Signal waves from boat
    for i in range(3):
        radius = 15 + i * 15
        bbox = [boat_cx + 35 - radius, boat_cy - 70 - radius, boat_cx + 35 + radius, boat_cy - 70 + radius]
        draw.arc(bbox, -90, 90, fill=COLORS['cyan'], width=2)

    # Fish with sensors
    fish_positions = [(cx - 80, cy + 60), (cx - 40, cy + 90), (cx + 20, cy + 70), (cx + 70, cy + 100)]
    for fx, fy in fish_positions:
        # Fish body
        draw.ellipse([fx - 15, fy - 8, fx + 15, fy + 8], fill=COLORS['teal'], outline=COLORS['cyan'], width=1)
        # Tail
        draw.polygon([(fx + 12, fy), (fx + 25, fy - 8), (fx + 25, fy + 8)], fill=COLORS['teal'])
        # Sensor dot
        draw.ellipse([fx - 5, fy - 3, fx + 1, fy + 3], fill=COLORS['amber'])

    # Water waves
    for i in range(3):
        y_wave = cy + 35 + i * 8
        points = []
        for x in range(x_offset + 20, x_offset + size - 20, 5):
            y = y_wave + math.sin(x * 0.08 + i) * 4
            points.append((x, y))
        if len(points) > 1:
            draw.line(points, fill=COLORS['light_blue'], width=1)

    # Data display / monitoring
    monitor_x, monitor_y = cx + 80, cy - 80
    draw.rounded_rectangle([monitor_x - 30, monitor_y - 25, monitor_x + 30, monitor_y + 25],
                           radius=3, fill=COLORS['ai_bg'], outline=COLORS['cyan'], width=2)
    # Screen content - bar chart
    for i in range(4):
        h = 10 + (i * 7) % 20
        draw.rectangle([monitor_x - 22 + i * 12, monitor_y + 15 - h,
                        monitor_x - 14 + i * 12, monitor_y + 15], fill=COLORS['green'])

def draw_labels(draw, font_path):
    """Draw quadrant labels"""
    try:
        font_label = ImageFont.truetype(font_path, 16)
        font_small = ImageFont.truetype(font_path.replace('Bold', 'Regular'), 12)
    except:
        font_label = ImageFont.load_default()
        font_small = font_label

    labels = [
        (200, 30, "Underwater Communication", "수중통신"),
        (600, 30, "Artificial Intelligence", "인공지능"),
        (200, 430, "Wireless Communication", "무선통신"),
        (600, 430, "Maritime & Fishery ICT", "해양수산 ICT"),
    ]

    for x, y, eng, kor in labels:
        # English label
        bbox = draw.textbbox((0, 0), eng, font=font_label)
        text_width = bbox[2] - bbox[0]
        draw.text((x - text_width // 2, y), eng, fill=COLORS['white'], font=font_label)

        # Korean label
        bbox_k = draw.textbbox((0, 0), kor, font=font_small)
        text_width_k = bbox_k[2] - bbox_k[0]
        draw.text((x - text_width_k // 2, y + 22), kor, fill=COLORS['light_blue'], font=font_small)

def draw_center_logo(draw):
    """Draw center WCAI text"""
    cx, cy = WIDTH // 2, HEIGHT // 2

    # Center circle background
    draw.ellipse([cx - 50, cy - 50, cx + 50, cy + 50], fill=COLORS['ai_bg'], outline=COLORS['cyan'], width=3)
    draw.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], outline=COLORS['teal'], width=2)

def main():
    # Create base image
    img = Image.new('RGB', (WIDTH, HEIGHT), COLORS['underwater_bg'])
    draw = ImageDraw.Draw(img)

    quadrant_size = 400

    # Draw gradient backgrounds for each quadrant
    # Top-left: Underwater Communication
    draw_gradient_quadrant(draw, 0, 0, 400, 400, (10, 35, 65), (20, 55, 90))
    # Top-right: AI
    draw_gradient_quadrant(draw, 400, 0, 800, 400, (20, 30, 50), (35, 50, 75))
    # Bottom-left: Wireless
    draw_gradient_quadrant(draw, 0, 400, 400, 800, (15, 45, 75), (25, 60, 95))
    # Bottom-right: Maritime ICT
    draw_gradient_quadrant(draw, 400, 400, 800, 800, (10, 50, 65), (25, 65, 85))

    # Draw dividing lines
    draw.line([(400, 0), (400, 800)], fill=COLORS['divider'], width=4)
    draw.line([(0, 400), (800, 400)], fill=COLORS['divider'], width=4)

    # Accent lines on dividers
    draw.line([(398, 0), (398, 800)], fill=COLORS['cyan'], width=1)
    draw.line([(402, 0), (402, 800)], fill=COLORS['cyan'], width=1)
    draw.line([(0, 398), (800, 398)], fill=COLORS['cyan'], width=1)
    draw.line([(0, 402), (800, 402)], fill=COLORS['cyan'], width=1)

    # Draw each quadrant's visualization
    draw_underwater_communication(draw, 0, 60, 400)
    draw_artificial_intelligence(draw, 400, 60, 400)
    draw_wireless_communication(draw, 0, 460, 400)
    draw_maritime_ict(draw, 400, 460, 400)

    # Draw labels
    font_path = "/sessions/inspiring-tender-hypatia/mnt/.skills/skills/canvas-design/canvas-fonts/WorkSans-Bold.ttf"
    draw_labels(draw, font_path)

    # Draw center logo area
    draw_center_logo(draw)

    # Add WCAI text in center
    try:
        font_center = ImageFont.truetype(font_path, 24)
    except:
        font_center = ImageFont.load_default()

    cx, cy = WIDTH // 2, HEIGHT // 2
    text = "WCAI"
    bbox = draw.textbbox((0, 0), text, font=font_center)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    draw.text((cx - text_width // 2, cy - text_height // 2 - 2), text, fill=COLORS['amber'], font=font_center)

    # Corner accents
    corner_size = 20
    corners = [(0, 0), (WIDTH - corner_size, 0), (0, HEIGHT - corner_size), (WIDTH - corner_size, HEIGHT - corner_size)]
    for cx, cy in corners:
        draw.rectangle([cx, cy, cx + corner_size, cy + 3], fill=COLORS['cyan'])
        draw.rectangle([cx, cy, cx + 3, cy + corner_size], fill=COLORS['cyan'])

    # Save the image
    output_path = "/sessions/inspiring-tender-hypatia/mnt/Claude_CoWork/wcai-lab-website/images/hero-image.png"
    img.save(output_path, 'PNG', quality=95)
    print(f"Image saved to: {output_path}")

    return output_path

if __name__ == "__main__":
    main()
