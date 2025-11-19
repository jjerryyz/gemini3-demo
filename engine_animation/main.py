# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "matplotlib",
#     "numpy",
# ]
# ///

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle, Circle, Polygon

def update(frame):
    ax.clear()
    ax.set_xlim(-2, 2)
    ax.set_ylim(-1, 5)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Engine parameters
    crank_radius = 0.8
    rod_length = 2.5
    piston_height = 0.8
    piston_width = 1.6
    cylinder_width = 1.8
    cylinder_height = 4.0
    cylinder_y_offset = 0.5
    
    # Cycle calculation (0 to 720 degrees for 4-stroke)
    angle_deg = frame % 720
    angle_rad = np.radians(angle_deg)
    
    # Crank position
    crank_x = crank_radius * np.sin(angle_rad)
    crank_y = crank_radius * np.cos(angle_rad)
    
    # Piston pin position (using cosine rule/geometry)
    # x = crank_x
    # y = crank_y + sqrt(rod_length^2 - (piston_x - crank_x)^2) ? 
    # Actually simpler: Piston moves only in Y. Crank center is (0,0).
    # Piston pin x is 0.
    # Wait, if crank rotates, the rod connects crank_pin to piston_pin.
    # Piston pin is at (0, y_piston). Crank pin is at (crank_x, crank_y).
    # distance is rod_length.
    # rod_length^2 = (0 - crank_x)^2 + (y_piston - crank_y)^2
    # y_piston - crank_y = sqrt(rod_length^2 - crank_x^2)
    # y_piston = crank_y + sqrt(rod_length^2 - crank_x^2)
    
    piston_y = crank_y + np.sqrt(rod_length**2 - crank_x**2)
    
    # Determine Stroke
    stroke = ""
    bg_color = "white"
    valve_intake_open = False
    valve_exhaust_open = False
    spark = False
    
    if 0 <= angle_deg < 180:
        stroke = "Intake (吸气)"
        valve_intake_open = True
        # Fuel mix color
        bg_color = "#e6f7ff" # Light blue
    elif 180 <= angle_deg < 360:
        stroke = "Compression (压缩)"
        # Compressed mix color getting darker
        factor = (angle_deg - 180) / 180
        bg_color = (1 - 0.5*factor, 1 - 0.5*factor, 1) # Blueish to Darker
    elif 360 <= angle_deg < 540:
        stroke = "Power (做功)"
        spark = (angle_deg < 380) # Spark at beginning
        # Explosion color
        bg_color = "#ffcccc" # Reddish
        if spark:
            bg_color = "#ffff00" # Yellow flash
    else:
        stroke = "Exhaust (排气)"
        valve_exhaust_open = True
        bg_color = "#eeeeee" # Grey smoke
        
    # Draw Cylinder
    rect_cyl = Rectangle((-cylinder_width/2, cylinder_y_offset), cylinder_width, cylinder_height, 
                         linewidth=2, edgecolor='black', facecolor='none', zorder=1)
    ax.add_patch(rect_cyl)
    
    # Draw Chamber Content (Background color inside cylinder, above piston)
    chamber_h = (cylinder_y_offset + cylinder_height) - (piston_y + piston_height/2)
    if chamber_h > 0:
        rect_chamber = Rectangle((-cylinder_width/2 + 0.05, piston_y + piston_height/2), 
                                 cylinder_width - 0.1, chamber_h,
                                 facecolor=bg_color, zorder=0)
        ax.add_patch(rect_chamber)

    # Draw Piston
    rect_piston = Rectangle((-piston_width/2, piston_y - piston_height/2), piston_width, piston_height,
                            linewidth=1, edgecolor='black', facecolor='#ddd', zorder=2)
    ax.add_patch(rect_piston)
    
    # Draw Crankshaft circle path
    circle_path = Circle((0, 0), crank_radius, linestyle='--', edgecolor='gray', fill=False, alpha=0.5)
    ax.add_patch(circle_path)
    
    # Draw Crank arm
    ax.plot([0, crank_x], [0, crank_y], 'k-', linewidth=3, zorder=3)
    
    # Draw Connecting Rod
    ax.plot([crank_x, 0], [crank_y, piston_y], 'k-', linewidth=3, zorder=3)
    
    # Draw Pins
    ax.plot(0, 0, 'ko', markersize=5) # Main bearing
    ax.plot(crank_x, crank_y, 'ko', markersize=5) # Crank pin
    ax.plot(0, piston_y, 'ko', markersize=5) # Piston pin

    # Draw Valves
    # Intake Valve (Left)
    v_y = cylinder_y_offset + cylinder_height
    v_x_in = -cylinder_width/4
    v_offset_in = -0.2 if valve_intake_open else 0
    ax.plot([v_x_in, v_x_in], [v_y, v_y + 0.5], 'k-', linewidth=2) # Stem
    ax.add_patch(Polygon([[v_x_in - 0.2, v_y + v_offset_in], [v_x_in + 0.2, v_y + v_offset_in], [v_x_in, v_y + v_offset_in - 0.1]], color='black'))
    
    # Exhaust Valve (Right)
    v_x_ex = cylinder_width/4
    v_offset_ex = -0.2 if valve_exhaust_open else 0
    ax.plot([v_x_ex, v_x_ex], [v_y, v_y + 0.5], 'k-', linewidth=2) # Stem
    ax.add_patch(Polygon([[v_x_ex - 0.2, v_y + v_offset_ex], [v_x_ex + 0.2, v_y + v_offset_ex], [v_x_ex, v_y + v_offset_ex - 0.1]], color='black'))

    # Draw Spark Plug
    ax.plot([0, 0], [v_y, v_y + 0.3], 'k-', linewidth=1)
    if spark:
        ax.plot(0, v_y - 0.1, 'y*', markersize=15, zorder=5)

    # Title and Info
    ax.text(0, -1.5, f"Stroke: {stroke}\nAngle: {angle_deg:.0f}°", ha='center', fontsize=12)
    ax.set_title("4-Stroke Engine Principle (四冲程发动机原理)", fontsize=14)

# Set up the plot
fig, ax = plt.subplots(figsize=(6, 8))

# Create animation
# 720 degrees total, let's say 5 degrees per frame -> 144 frames
frames = np.arange(0, 720, 5)
ani = animation.FuncAnimation(fig, update, frames=frames, interval=50, repeat=True)

print("Starting animation...")
plt.show()

