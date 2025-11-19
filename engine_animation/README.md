# Engine Animation

This project contains a Python script to visualize the 4-stroke internal combustion engine principle.

## Prerequisites

- Python 3.12+
- `uv` (recommended for dependency management)

## How to Run

Run the script directly with `uv`:

```bash
uv run engine_animation/main.py
```

This will install the required dependencies (`matplotlib`, `numpy`) and start the animation window.

## Description

The animation demonstrates the four strokes:
1. **Intake (吸气)**: Intake valve opens, piston moves down, sucking in air/fuel mixture (Light Blue).
2. **Compression (压缩)**: Valves closed, piston moves up, compressing the mixture (Darkening Blue).
3. **Power (做功)**: Spark plug fires, mixture explodes (Yellow/Red), pushing piston down.
4. **Exhaust (排气)**: Exhaust valve opens, piston moves up, pushing out exhaust gases (Grey).


