# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation image when they are missing, ensuring no redundant installations that would void the image.

## Possible Strategies
1. Inspect the current image to identify available outputs and remaining resources.
2. Install only the components required to satisfy Preview and Print prerequisites.
3. Submit when both required outputs are confirmed ready.

## Retrieved Lessons
- **component-installation-sequencing-with-prerequisite-validation**: Provides pattern for validating installation order and dependencies.
- **dependency-cu07-cu07-r11**: Preview requires layout_ready and screen_ready as prerequisites.
- **dependency-cu07-cu07-r13**: Print requires layout_ready and raster_ready as prerequisites.

## Execution Checklist
1. **Inspect** the current image to confirm available outputs and remaining resources.
2. If **layout_ready** is missing, install it using `install_layout`.
3. If **screen_ready** is missing, install it using `install_screen`.
4. If **raster_ready** is missing, install it using `install_raster`.
5. Install **preview_ready** using `install_preview`.
6. Install **print_ready** using `install_print`.
7. **Submit** when both `preview_ready` and `print_ready` are confirmed in available_outputs.

## Cautions
- Avoid installing components already present in `available_outputs` to prevent image voiding.
- Ensure work units are available for each installation attempt (1 work unit per install).
- Do not assume dependencies between Preview and Print unless explicitly validated by inspection.
- Submit only when both required outputs are fully achieved and no voiding has occurred.

Current observations and environment feedback always override this skill.