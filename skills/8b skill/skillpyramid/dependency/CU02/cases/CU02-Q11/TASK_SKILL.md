# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output requirements while respecting dependency constraints and resource limits.

## Possible Strategies
1. Use `inspect` to verify starting stock and available resources
2. Install required components in dependency-respecting order
3. Submit when both `preview_ready` and `print_ready` are available

## Retrieved Lessons
- **Dependency Validation**: Confirm all prerequisites (font, glyph, layout, raster, runtime, screen, text) are present in starting stock before installation
- **Sequential Installation**: Follow the linear dependency resolution framework to avoid voiding the image
- **Submission Criteria**: Only submit when both required outputs are present in `available_outputs`

## Execution Checklist
1. **Initial Inspection**: 
   - Use `inspect` to confirm starting_stock contains: font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, screen_ready, text_ready
   - Verify 11 work_units and 13 remaining_calls

2. **Install Preview**: 
   - Execute `install_preview` to produce `preview_ready`
   - Confirm no missing_processing_prerequisite errors

3. **Install Print**: 
   - Execute `install_print` to produce `print_ready`
   - Ensure no duplicate installations or missing prerequisites

4. **Final Submission**: 
   - Call `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`
   - Confirm submission success with `publication_accepted` status

## Cautions
- Do not install unnecessary components (e.g., export, pdf, screen) that could void the image
- Monitor work_units (11 available) and remaining_calls (13 max)
- If any installation fails, restart from the inspect step to validate dependencies
- Submission is final - ensure both required outputs are ready before executing