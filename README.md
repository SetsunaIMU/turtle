
*** Project Structure *** 

README.md # this file (overview of this lab)
turtle_art.py # Main turtle graphics implementation (OOP style)
picture # this is the floder to instorage art 1-9


---
*** Design Overview ***
Class Structure
Turtle Class
Purpose: Handles all turtle graphics operations and art generation.

Attributes:

Built-in turtle module configuration (speed, background, color mode)

Key Methods:

__init__(self): Initializes turtle environment with optimal settings

draw_polygon(self, num_sides, size, orientation, location, color, border_size): Core method for drawing polygons with customizable parameters

get_new_color(self): Generates random RGB colors for vibrant artwork

create_art(self, range_art, range2=0, check=''): Main art generation method with multiple modes

Drawing Methods:
Basic Shapes: Regular polygons (3-5 sides)

Inside Mode: Nested polygons (2 layers)

Random Mode: Random choice between None layer or double layers

---

### Requirements
- Python 3.x

---

##  How to Use

To run the demonstration script, execute `turtle_art.py` from your terminal:
```bash