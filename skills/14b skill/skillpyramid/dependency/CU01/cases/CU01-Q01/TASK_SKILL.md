# Export and Preview Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with minimal calls, ensuring all dependencies are met before submission.

## Possible Strategies
1. Use dependency-aware installation sequence from retrieved skills.
2. Reuse existing components (font_ready, glyph_ready, runtime_ready, text_ready) from starting_stock.
3. Install required dependencies (Layout, PDF) before Export and Preview if they are prerequisites.

## Retrieved Lessons
- **component-installation-with-dependency-chain**: Strategy for installing components with prerequisites.
- **dependency-cu01-cu01-r01**: Export may require Layout and PDF as prerequisites.
- **dependency-cu01-cu01-r12**: Preview may require Layout as a prerequisite.

## Execution Checklist
1. **Inspect** the work image to confirm available_outputs (font_ready, glyph_ready, runtime_ready, text_ready) and remaining resources.
2. **Install Layout** if it is a prerequisite for Export or Preview (based on dependency patterns).
3. **Install PDF** if it is a prerequisite for Export (based on dependency patterns).
4. **Install Export** using `install_export` to achieve `export_ready`.
5. **Install Preview** using `install_preview` to achieve `preview_ready`.
6. **Submit** using `submit_installation` only when both `export_ready` and `preview_ready` are confirmed via inspection.

## Cautions
- Installing components with unmet prerequisites (e.g., Export without Layout/PDF) will void the image.
- Avoid installing components already present in starting_stock (font, glyph, runtime, text).
- Work units (11 available) are sufficient but must be used efficiently.
- Submission must only occur when both required outputs (`export_ready` and `preview_ready`) are explicitly confirmed.

Current observations and environment feedback always override this skill.