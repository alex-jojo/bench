# Preview Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) on a workstation when it is the only missing required output, following dependency rules and resource constraints.

## Possible Strategies
1. Confirm that Preview is the only missing component by inspecting available outputs.
2. Install Preview using the dedicated `install_preview` tool.
3. Submit the work order once `preview_ready` is confirmed.

## Retrieved Lessons
- **Component Installation Prerequisite Chain Pattern**: Confirms the need to inspect available outputs and install missing prerequisites in sequence. In this case, no prerequisites for Preview are explicitly required based on the starting_stock.
- **Dependency-cu12-cu12-r01**: Shows that components like `export`, `font`, `glyph`, `layout`, `pdf`, and `runtime` are already installed, suggesting they may not be prerequisites for Preview in this context.
- **Dependency-cu12-cu12-r05**: Confirms that `runtime` is already present, which may be a prerequisite for other components but not for Preview here.

## Execution Checklist
1. **Inspect** available outputs to confirm `preview_ready` is not already present and no prerequisites are missing.
2. **Install Preview** using `install_preview` (only if `preview_ready` is not already in starting_stock).
3. **Submit** using `submit_installation` once `preview_ready` is confirmed in available_outputs.

## Cautions
- Installing Preview when it is already ready or installing with missing prerequisites will permanently void the image.
- Verify that no unmet dependencies exist for Preview (e.g., layout, runtime, or other components) before installation.
- Use the fewest calls by avoiding redundant inspections or installations.

Current observations and environment feedback always override this skill.