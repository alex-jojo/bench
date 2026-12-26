# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation when starting from a preloaded image containing font, glyph, layout, pdf, raster, runtime, screen, and text components.

## Possible Strategies
1. Verify current component status via inspection
2. Install Preview component if missing (prerequisites already met)
3. Install Print component if missing (prerequisites likely met)
4. Submit when both required outputs are ready

## Retrieved Lessons
- **dependency-cu11-cu11-r11**: Confirmed that Preview installation requires runtime, glyph, font, layout, pdf, and screen components which are all present in the starting stock
- **component-installation-prerequisite-management**: Emphasizes dependency-aware sequencing and prerequisite validation before installation
- **system-component-installation-framework**: Provides submission-only-on-complete logic to ensure all required outputs are confirmed

## Execution Checklist
1. **Inspect** the current image to confirm available outputs and remaining resources
2. **Install Preview** component using `install_preview` if `preview_ready` is not in available_outputs
3. **Install Print** component using `install_print` if `print_ready` is not in available_outputs
4. **Submit** using `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in available_outputs

## Cautions
- Installing components with missing prerequisites will void the image (confirmed by dependency-cu11-cu11-r06)
- Work units are limited (11 available) but only 2 installations needed
- Must verify components are not already installed before attempting installation
- Print installation may require untested prerequisites (see dependency-cu11-cu11-r06 for potential issues)

Current observations and environment feedback always override this skill.