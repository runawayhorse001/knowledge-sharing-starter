# Knowledge Sharing Skill Tools

## Slide Builder
Script: scripts/build_slides.py
Input: slides/slides.json
Template: slides/template.pptx
Output: slides/presentation.pptx

## Diagram Renderer
Script: scripts/render_diagrams.py
Input: diagrams/*.mmd
Output: diagrams/*.png

## Demo Notebook Generator
Script: scripts/build_demo_notebook.py
Input: demo/demo_spec.json
Output: demo/demo.ipynb

## Tool Execution Order
1. slides.json
2. diagrams/*.mmd
3. demo/demo_spec.json
4. render diagrams
5. build slides
6. build demo notebook

