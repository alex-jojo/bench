# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no pre-installed outputs, ensuring all prerequisites are met.

## Possible Strategies
1. Install foundational components (runtime → glyph → font → text → layout) as prerequisites.
2. Install PDF and Raster components as prerequisites for Export and Print.
3. Install Export and Print components in sequence.
4. Submit when both export_ready and print_ready are achieved.

## Retrieved Lessons
- **dependency-cu02-cu02-r14**: Print installation requires foundational prerequisites (runtime → glyph → font → text → layout) and may require raster_ready.
- **dependency-cu02-cu02-r13**: Print installation requires foundational components and raster_ready.
- **core-installation-prerequisites**: Foundational components must be installed in sequence before higher-level components.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm no components are pre-installed.
2. **Install runtime** → produces runtime_ready.
3. **Install glyph** → produces glyph_ready.
4. **Install font** → produces font_ready.
5. **Install text** → produces text_ready.
6. **Install layout** → produces layout_ready.
7. **Install PDF** → produces pdf_ready (required for Export).
8. **Install raster** → produces raster_ready (required for Print).
9. **Install Export** → produces export_ready.
10. **Install Print** → produces print_ready.
11. **Submit** when both export_ready and print_ready are confirmed in available_outputs.

## Cautions
- Installing components out of sequence (e.g., skipping runtime_ready) will void the image.
- Reinstalling already-ready components (e.g., reinstalling runtime_ready) will void the image.
- Ensure work_units are sufficient for all required installations (11 units available initially).
- Independent installations (e.g., raster and PDF) may be reordered only if dependencies are satisfied.

Current observations and environment feedback always override this skill.