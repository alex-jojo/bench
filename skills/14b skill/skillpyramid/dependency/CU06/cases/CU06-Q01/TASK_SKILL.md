# Export and Preview Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components on a workstation where font, glyph, runtime, and text components are already preloaded.

## Possible Strategies
1. Inspect the current state to confirm available outputs
2. Install Export component if not already ready
3. Install Preview component if not already ready
4. Submit when both target components are ready

## Retrieved Lessons
- Use dependency validation patterns from similar installation skills (dependency-cu06-cu06-r02, layout-installation-with-dependency-chain)
- Verify work units availability before installation attempts
- Avoid redundant installations of already-ready components

## Execution Checklist
1. Use `inspect` to verify current available_outputs and remaining work units
2. If `export_ready` is missing:
   - Use `install_export` (consumes 1 work unit)
3. If `preview_ready` is missing:
   - Use `install_preview` (consumes 1 work unit)
4. After both targets are ready:
   - Use `submit_installation` to finalize the work order

## Cautions
- Do not install components with unmet dependencies (validate through inspection first)
- Confirm work units availability before installation attempts (11 units available initially)
- Avoid reinstalling components already present in starting_stock
- Submit only when both export_ready AND preview_ready are explicitly ready

Current observations and environment feedback always override this skill.