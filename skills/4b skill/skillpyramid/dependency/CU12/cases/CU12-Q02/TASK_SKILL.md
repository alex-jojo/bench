# Install Export for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required output `export_ready` when other components (font_ready, glyph_ready, runtime_ready, text_ready) are already available.

## Possible Strategies
1. **Inspect current available outputs** to confirm `export_ready` is not already installed.
2. **Install the Export component** using the dedicated tool `install_export`.
3. **Submit the installation** once `export_ready` is confirmed.

## Retrieved Lessons
- **dependency-cu12-cu12-r01**: Installing components in the correct order (e.g., `runtime`, `glyph`, `font`, `layout`, `pdf`, then `export`) ensures success. However, since `pdf_ready` is not in the starting stock, this sequence is not required here.
- **dependency-cu12-cu12-r17**: Install components in a verified order to avoid missing prerequisites. In this case, `export_ready` does not depend on other components beyond the starting stock.

## Execution Checklist
1. **Inspect** the current available outputs to confirm `export_ready` is not already present.
2. **Install Export** using `install_export` (no prerequisites required based on the task context).
3. **Submit** the installation once `export_ready` is confirmed in `available_outputs`.

## Cautions
- Avoid installing components already present in the starting stock (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).
- Ensure no prerequisites are missing for `export_ready` before installation. While the task context does not list prerequisites for `export_ready`, the single-use installation rule applies: installing a component with missing prerequisites voids the image.
- Submit only when `export_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.