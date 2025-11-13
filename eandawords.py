import re

text = """The morning sun rose slowly over the quiet village, painting the sky with shades of gold and pink.
Birds began to sing softly, welcoming a new day filled with endless possibilities. 
In the distance, farmers prepared their fields, and children laughed as they ran toward the river. 
The smell of freshly baked bread filled the air, drifting from small houses where families gathered for breakfast. 
Everything seemed calm, peaceful, and alive. 
Each moment carried a sense of hope, reminding everyone that no matter how difficult yesterday was, today offered another chance to begin again—with courage, kindness, and love.."""

pattern = r"\b[aeAE]\w*"

words = re.findall(pattern, text)
print("Words starting with a or e are:", words)