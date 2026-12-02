# Install Export and Preview Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the required outputs, ensuring all prerequisites are met to avoid voiding the image.

## Possible Strategies
1. **Check Available Outputs**: Use `inspect` to verify current available outputs and remaining resources.
2. **Install Missing Components**: Install `install_export` if not already ready. Install `install_preview` only after ensuring all prerequisites (e.g., `layout_ready`, `pdf_ready`) are installed.
3. **Submit When Complete**: Use `submit_installation` once both `export_ready` and `preview_ready` are confirmed.

## Retrieved Lessons
- **Prerequisite Sequence**: Install foundational components (runtime, glyph, font, text, layout, pdf) before installing `preview_ready` to avoid voiding the image.
- **Single-Use Installation**: Installing a component with missing prerequisites voids the image and ends the order.
- **Resource Constraints**: Limited release_candidates (1) restricts the number of installations.

## Execution Checklist
1. **Inspect Current State**: 
   - Use `inspect` to confirm available outputs and remaining work units.
   - Verify if `export_ready` and `preview_ready` are already present.
2. **Install Export**: 
   - If `export_ready` is not present, execute `install_export`.
   - This uses 1 release_candidate and 1 work unit.
3. **Install Preview Prerequisites**: 
   - If `preview_ready` is not present, install `layout_ready` and `pdf_ready` (if not already available).
   - These require additional release_candidates, which may not be available due to resource constraints.
4. **Install Preview**: 
   - If prerequisites are met, execute `install_preview`.
   - This uses 1 release_candidate and 1 work unit.
5. **Submit**: 
   - Once both `export_ready` and `preview_ready` are confirmed in `available_outputs`, use `submit_installation`.

## Cautions
- **Resource Limitations**: Only 1 release_candidate is available. Installing multiple components may exceed this limit.
- **Prerequisite Failures**: Installing `preview_ready` without required components voids the image. Ensure all prerequisites are installed before attempting this.
- **Work Unit Constraints**: Installing components without sufficient work units has no effect. Monitor remaining work units before installation.
- **Image Voiding**: Any installation with missing prerequisites permanently voids the image and ends the order.

Current observations and environment feedback always override this skill.