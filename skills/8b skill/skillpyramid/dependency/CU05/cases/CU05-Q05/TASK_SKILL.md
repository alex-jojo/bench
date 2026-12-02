# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target workstation requirements, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Verify runtime_ready is available (already in starting_stock)
2. Install preview_ready using install_preview
3. Install print_ready using install_print
4. Confirm both outputs are ready before submission

## Retrieved Lessons
- **runtime-installation**: runtime_ready is a prerequisite for multiple components, already available in starting_stock
- **dependency-cu05-cu05-r12**: Preview installation requires runtime_ready (already satisfied)
- **dependency-cu05-cu05-r03**: Font installation requires runtime (already satisfied, but font_ready is already in starting_stock)

## Execution Checklist
- **Verify runtime_ready**: Confirm runtime_ready is in available_outputs (already in starting_stock)
- **Install Preview**: Execute `install_preview` to produce preview_ready
- **Install Print**: Execute `install_print` to produce print_ready
- **Confirm Completion**: Verify both preview_ready and print_ready are in available_outputs
- **Submit Workstation**: Execute `submit_installation` when both required outputs are ready

## Cautions
- Installing components with missing prerequisites will void the image (confirmed: runtime_ready is already available)
- Starting_stock contains font_ready and glyph_ready which may affect dependency calculations (no impact on preview/print installation)
- Work_units (11) and remaining_calls (13) are sufficient for two installation steps (2 work units used)

Current observations and environment feedback always override this skill.