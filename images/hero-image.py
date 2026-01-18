#!/usr/bin/env python3
"""
Aquatic Frequencies - Hero Image for WCAI Lab
A sophisticated abstract composition referencing:
- Wireless communication (radio waves, signal propagation)
- Artificial Intelligence (neural network patterns)
- Underwater communication (acoustic waves, sonar)
- Marine/Fishery (organic flow, ocean depth)
"""

from PIL import Image, ImageDraw, ImageFont
import math
import os

# Canvas dimensions
WIDTH = 800
HEIGHT = 800

# Color palette - ocean depths to signal frequencies
COLORS = {
    'deep_ocean': (15, 32, 55),        # Deep navy
    'mid_depth': (25, 55, 90),          # Ocean blue
    'shallow': (35, 85, 130),           # Brighter blue
    'signal_teal': (45, 150, 170),      # Electric teal
    'freq_cyan': (80, 195, 210),        # Cyan signal
    'data_amber': (255, 180, 80),       # Warm amber
    'highlight': (255, 220, 150),       # Light accent
    'white': (255, 255, 255),
}

def create_gradient_background(draw, width, height):
    """Create deep ocean gradient background"""
    for y in range(height):
        ratio = y / height
        # Gradient from deep to mid-depth
        r = int(COLORS['deep_ocean'][0] * (1 - ratio * 0.3) + COLORS['mid_depth'][0] * ratio * 0.3)
        g = int(COLORS['deep_ocean'][1] * (1 - ratio * 0.3) + COLORS['mid_depth'][1] * ratio * 0.3)
        b = int(COLORS['deep_ocean'][2] * (1 - ratio * 0.3) + COLORS['mid_depth'][2] * ratio * 0.3)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

def draw_signal_waves(draw, cx, cy, max_radius, color, alpha_base=80):
    """Draw concentric signal waves (radio/acoustic)"""
    for i in range(15):
        radius = 30 + i * (max_radius / 15)
        alpha = max(10, alpha_base - i * 5)
        # Create color with varying opacity effect through line width
        line_width = max(1, 3 - i // 5)

        # Draw arc segments for more artistic effect
        for angle_start in range(0, 360, 45):
            if (i + angle_start // 45) % 3 != 0:  # Skip some for variation
                angle_end = angle_start + 35
                bbox = [cx - radius, cy - radius, cx + radius, cy + radius]
                color_with_fade = (
                    color[0],
                    color[1],
                    color[2],
                    alpha
                )
                draw.arc(bbox, angle_start, angle_end, fill=color, width=line_width)

def draw_full_rings(draw, cx, cy, rings_data):
    """Draw complete concentric rings"""
    for radius, color, width in rings_data:
        bbox = [cx - radius, cy - radius, cx + radius, cy + radius]
        draw.ellipse(bbox, outline=color, width=width)

def draw_neural_nodes(draw, nodes, connections):
    """Draw AI neural network inspired nodes and connections"""
    # Draw connections first
    for start_idx, end_idx, alpha in connections:
        if start_idx < len(nodes) and end_idx < len(nodes):
            x1, y1, _ = nodes[start_idx]
            x2, y2, _ = nodes[end_idx]
            # Gradient line simulation
            steps = 20
            for i in range(steps):
                ratio = i / steps
                x = x1 + (x2 - x1) * ratio
                y = y1 + (y2 - y1) * ratio
                fade = int(alpha * (1 - abs(ratio - 0.5) * 2) * 0.5)
                color = (COLORS['signal_teal'][0], COLORS['signal_teal'][1], COLORS['signal_teal'][2])
                draw.ellipse([x-1, y-1, x+1, y+1], fill=color)

    # Draw nodes
    for x, y, size in nodes:
        # Outer glow
        for r in range(size + 8, size, -2):
            alpha_color = (
                COLORS['freq_cyan'][0],
                COLORS['freq_cyan'][1],
                COLORS['freq_cyan'][2]
            )
            draw.ellipse([x-r, y-r, x+r, y+r], outline=alpha_color, width=1)
        # Core
        draw.ellipse([x-size, y-size, x+size, y+size], fill=COLORS['data_amber'])
        # Center highlight
        draw.ellipse([x-size//2, y-size//2, x+size//2, y+size//2], fill=COLORS['highlight'])

def draw_flow_lines(draw, width, height):
    """Draw organic flow lines suggesting ocean currents and data streams"""
    # Multiple flowing curves
    curves_data = [
        (150, 0.015, 80, COLORS['shallow']),
        (250, 0.012, 60, COLORS['signal_teal']),
        (350, 0.018, 100, COLORS['mid_depth']),
        (450, 0.010, 70, COLORS['shallow']),
        (550, 0.014, 90, COLORS['signal_teal']),
    ]

    for base_y, freq, amplitude, color in curves_data:
        points = []
        for x in range(0, width + 10, 5):
            y = base_y + math.sin(x * freq) * amplitude + math.sin(x * freq * 2.5) * (amplitude * 0.3)
            points.append((x, y))

        if len(points) > 1:
            # Draw the flowing line
            for i in range(len(points) - 1):
                draw.line([points[i], points[i+1]], fill=color, width=2)

def draw_data_particles(draw, width, height):
    """Draw small particles suggesting data points, plankton, signals"""
    import random
    random.seed(42)  # Consistent pattern

    for _ in range(200):
        x = random.randint(50, width - 50)
        y = random.randint(50, height - 50)
        size = random.choice([1, 1, 1, 2, 2, 3])

        # Vary colors based on position (depth)
        depth_ratio = y / height
        if depth_ratio < 0.3:
            color = COLORS['freq_cyan']
        elif depth_ratio < 0.6:
            color = COLORS['signal_teal']
        else:
            color = COLORS['shallow']

        # Some special amber particles (data highlights)
        if random.random() < 0.1:
            color = COLORS['data_amber']
            size = max(2, size)

        draw.ellipse([x-size, y-size, x+size, y+size], fill=color)

def draw_frequency_bars(draw, x, y, width_range, color):
    """Draw frequency spectrum visualization bars"""
    import random
    random.seed(123)

    bar_width = 3
    spacing = 6
    num_bars = width_range // spacing

    for i in range(num_bars):
        bar_x = x + i * spacing
        # Create wave-like height pattern
        height = 15 + math.sin(i * 0.3) * 10 + random.randint(-3, 3)
        draw.rectangle([bar_x, y - height, bar_x + bar_width, y + height], fill=color)

def draw_grid_overlay(draw, width, height):
    """Draw subtle scientific grid overlay"""
    grid_color = (COLORS['shallow'][0], COLORS['shallow'][1], COLORS['shallow'][2])

    # Very subtle grid lines
    for x in range(0, width, 50):
        if x % 100 == 0:
            draw.line([(x, 0), (x, height)], fill=grid_color, width=1)

    for y in range(0, height, 50):
        if y % 100 == 0:
            draw.line([(0, y), (width, y)], fill=grid_color, width=1)

def draw_coordinate_markers(draw, font_path):
    """Draw minimal scientific coordinate markers"""
    try:
        font_small = ImageFont.truetype(font_path, 10)
    except:
        font_small = ImageFont.load_default()

    markers = [
        (50, 750, "0.00"),
        (200, 750, "0.25"),
        (400, 750, "0.50"),
        (600, 750, "0.75"),
        (750, 750, "1.00"),
    ]

    text_color = (COLORS['signal_teal'][0], COLORS['signal_teal'][1], COLORS['signal_teal'][2])
    for x, y, text in markers:
        draw.text((x, y), text, fill=text_color, font=font_small)

def main():
    # Create base image
    img = Image.new('RGB', (WIDTH, HEIGHT), COLORS['deep_ocean'])
    draw = ImageDraw.Draw(img)

    # 1. Gradient background
    create_gradient_background(draw, WIDTH, HEIGHT)

    # 2. Subtle grid overlay (scientific feel)
    draw_grid_overlay(draw, WIDTH, HEIGHT)

    # 3. Flow lines (ocean currents / data streams)
    draw_flow_lines(draw, WIDTH, HEIGHT)

    # 4. Data particles (plankton / data points)
    draw_data_particles(draw, WIDTH, HEIGHT)

    # 5. Main signal waves from center-right (wireless communication)
    draw_signal_waves(draw, 550, 350, 400, COLORS['signal_teal'], 60)

    # 6. Secondary waves from lower left (underwater acoustic)
    draw_signal_waves(draw, 200, 550, 300, COLORS['shallow'], 40)

    # 7. Concentric rings (sonar / signal propagation)
    rings = [
        (80, COLORS['freq_cyan'], 2),
        (120, COLORS['signal_teal'], 1),
        (160, COLORS['freq_cyan'], 2),
        (220, COLORS['signal_teal'], 1),
        (280, COLORS['shallow'], 1),
    ]
    draw_full_rings(draw, 550, 350, rings)

    # 8. Neural network nodes (AI representation)
    nodes = [
        (400, 200, 6),
        (500, 280, 8),
        (320, 350, 5),
        (600, 380, 7),
        (450, 450, 6),
        (550, 500, 5),
        (380, 550, 4),
        (650, 550, 6),
        (280, 450, 5),
        (720, 420, 4),
        (180, 300, 4),
        (250, 200, 5),
    ]

    connections = [
        (0, 1, 100), (1, 2, 80), (1, 3, 90), (2, 4, 70),
        (3, 4, 85), (4, 5, 75), (5, 6, 60), (5, 7, 80),
        (2, 8, 65), (3, 9, 70), (0, 10, 55), (0, 11, 60),
        (8, 6, 50), (9, 7, 55), (10, 8, 45), (11, 0, 50),
    ]

    draw_neural_nodes(draw, nodes, connections)

    # 9. Frequency spectrum bars (signal analysis)
    draw_frequency_bars(draw, 60, 680, 200, COLORS['data_amber'])

    # 10. Coordinate markers
    font_path = "/sessions/inspiring-tender-hypatia/mnt/.skills/skills/canvas-design/canvas-fonts/DMMono-Regular.ttf"
    draw_coordinate_markers(draw, font_path)

    # 11. Add subtle corner accents
    # Top right - frequency indicator
    draw.rectangle([700, 30, 770, 32], fill=COLORS['data_amber'])
    draw.rectangle([700, 38, 750, 40], fill=COLORS['signal_teal'])
    draw.rectangle([700, 46, 730, 48], fill=COLORS['freq_cyan'])

    # Bottom right - depth scale
    for i in range(5):
        y = 600 + i * 25
        width = 30 - i * 5
        alpha_blue = (
            int(COLORS['freq_cyan'][0] * (1 - i * 0.15)),
            int(COLORS['freq_cyan'][1] * (1 - i * 0.15)),
            int(COLORS['freq_cyan'][2] * (1 - i * 0.15))
        )
        draw.rectangle([740, y, 740 + width, y + 15], fill=alpha_blue)

    # Save the image
    output_path = "/sessions/inspiring-tender-hypatia/mnt/Claude_CoWork/wcai-lab-website/images/hero-image.png"
    img.save(output_path, 'PNG', quality=95)
    print(f"Image saved to: {output_path}")

    return output_path

if __name__ == "__main__":
    main()
