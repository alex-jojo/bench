# Install Export, Preview, and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to meet the workstation requirements while validating prerequisites to avoid irreversible failures.

## Possible Strategies
1. Validate prerequisites for Preview and Print using dependency checks
2. Install missing components in prerequisite order
3. Confirm all required outputs are ready before submission

## Retrieved Lessons
- Use prerequisite validation to prevent installation failures (from dependency-cu09-cu09-r06)
- Install components in dependency order to avoid voiding the image (from dependency-cu09-cu09-r11)
- Monitor work units and remaining calls to avoid exceeding limits (from dependency-cu09-cu09-r01)

## Execution Checklist
1. **Inspect Initial State**  
   Use `inspect` to confirm available_outputs includes:  
   - export_ready (already present)  
   - font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready (from starting_stock)  

2. **Install Missing Prerequisites for Preview**  
   - Install `text_ready` via `install_text`  
   - Install `screen_ready` via `install_screen`  

3. **Install Preview Component**  
   - Install `preview_ready` via `install_preview`  

4. **Install Print Component**  
   - Install `print_ready` via `install_print`  

5. **Submit Workstation**  
   - Use `submit_installation` when all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs  

## Cautions
- Installing with missing prerequisites will void the image (common_instructions)
- Work units are limited (11 available); each installation consumes 1 unit
- Submit only when all required outputs are confirmed ready
- Verify available_outputs after each installation to avoid irreversible failures
- The sequence assumes dependencies are met; alternative orders may require additional validation