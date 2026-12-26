# Export and Preview Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation where font, glyph, runtime, and text are already preloaded.

## Possible Strategies
1. Use `inspect` to confirm current state and available resources
2. Install Export component if not already ready
3. Install Preview component if not already ready
4. Submit when both required outputs are ready

## Retrieved Lessons
- From *component-installation-dependency-management*: 
  - Always validate prerequisites before installation
  - Reuse existing outputs in starting_stock
  - Submit only when all required outputs are explicitly ready

- From *dependency-cu04-cu04-r06*: 
  - Glyph installation requires runtime_ready as prerequisite
  - Installing with missing prerequisites voids the image

## Execution Checklist
1. Use `inspect` to confirm current available_outputs and remaining work_units
2. If export_ready not present in available_outputs:
   - Execute `install_export` (costs 1 work unit)
3. If preview_ready not present in available_outputs:
   - Execute `install_preview` (costs 1 work unit)
4. After both export_ready and preview_ready are present in available_outputs:
   - Execute `submit_installation`

## Cautions
- Do not install components that are already ready (avoids voiding the image)
- Verify sufficient work units remain for all required installations
- Hidden dependencies for Export/Preview components may exist (validate through inspection)
- If installation fails, check for unmet prerequisites not explicitly documented

Current observations and environment feedback always override this skill.