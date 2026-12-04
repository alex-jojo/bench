# Export Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-component installation for export_ready when no dependencies are explicitly required

## Possible Strategies
Direct installation of Export component since it is the sole required output and no dependencies are indicated in the starting stock

## Retrieved Lessons
- dependency-cu12-cu12-r16: "Deliver export" requires checking starting_stock for existing outputs
- component-installation-dependency-management: Suggests no dependencies when not specified

## Execution Checklist
1. Use `inspect` to confirm export_ready is not already present in available_outputs
2. Install Export component using `install_export` (only if not already ready)
3. Verify export_ready appears in available_outputs
4. Submit using `submit_installation` when export_ready is confirmed

## Cautions
Assume no unmentioned prerequisites for Export installation, but verify through inspect if doubts exist. Never install a component that is already ready to avoid voiding the image. Submit only when the required output is explicitly ready.

Current observations and environment feedback always override this skill.