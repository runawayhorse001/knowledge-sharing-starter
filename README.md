## Full Repo Structure

```bash
knowledge-sharing-starter/
├── .claude/
│   └── skills/
│       └── knowledge-sharing/
│           ├── SKILL.md
│           ├── agents.md
│           ├── workflow.md
│           ├── examples.md
│           ├── tools.md
│           └── presentation_feedback.md
├── slides/
│   ├── template.pptx          # Your real slide template
│   └── slides.json            # Generated
├── diagrams/
│   ├── architecture.mmd       # Generated diagram template
│   └── architecture.png       # Rendered
├── demo/
│   ├── demo_spec.json         # Generated demo
│   └── demo.ipynb             # Generated
│   └── templates/
│       ├── pyspark_basic.json
│       ├── ray_training.json
│       └── mlops_pipeline.json
├── scripts/
│   ├── build_slides.py
│   ├── render_diagrams.py
│   └── build_demo_notebook.py
└── talk/
    ├── slides/presentation.pptx
    ├── diagrams/*.png
    ├── demo/demo.ipynb
    ├── speaker_notes.md
    ├── outline.md
    └── references.md
```

## How to Run

Copy repo and place your real slide template at slides/template.pptx.

Open Claude Code in the repo.

Ask, for example:

Create a 30-minute PySpark knowledge sharing session.
Include diagrams and demo notebook.
Claude executes full workflow, including:


```bash
research → outline → slides → diagrams → demo notebook → speaker notes → feedback analysis
```
Produces final package in talk/:

```bash
talk/
 ├── slides/presentation.pptx
 ├── diagrams/*.png
 ├── demo/demo.ipynb
 ├── speaker_notes.md
 ├── outline.md
 └── references.md
```