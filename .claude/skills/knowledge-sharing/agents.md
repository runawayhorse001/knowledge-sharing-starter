# Knowledge Sharing Agents

## Research Agent
Goal: Collect key technical knowledge
Output: research.md

## Storyline Agent
Goal: Create logical presentation flow
Output: outline.md

## Slide Agent
Goal: Convert outline to slides.json
Output: slides.json

## Diagram Intelligence Agent
Goal: Decide which diagrams are needed per topic
Output: diagrams/*.mmd

## Diagram Agent
Goal: Generate images from diagrams/*.mmd
Output: diagrams/*.png

## Demo Agent
Goal: Generate demo notebook
Uses: demo/templates/*.json
Output: demo/demo.ipynb

## Speaker Notes Agent
Goal: Provide notes for each slide
Output: speaker_notes.md
