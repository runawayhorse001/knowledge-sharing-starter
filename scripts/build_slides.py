
from pptx import Presentation
import json

prs = Presentation("slides/template.pptx")

with open("slides/slides.json") as f:
    slides = json.load(f)

for slide_data in slides:
    layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(layout)
    slide.shapes.title.text = slide_data["title"]
    tf = slide.shapes.placeholders[1].text_frame
    for bullet in slide_data["bullets"]:
        p = tf.add_paragraph()
        p.text = bullet
        p.level = 0

prs.save("slides/presentation.pptx")
