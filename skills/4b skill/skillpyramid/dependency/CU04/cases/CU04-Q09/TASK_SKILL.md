# Install Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components when they are not already available in the starting stock, ensuring all required outputs (export_ready, preview_ready, print_ready) are confirmed as ready.

## Possible Strategies
1. **Inspect current state**: Verify which components are already ready (e.g., export_ready) and which are missing (e.g., preview_ready, print_ready).  
2. **Install missing components**: Execute `install_preview` and `install_print` in sequence if they are not already ready.  
3. **Submit when complete**: Confirm all required outputs are ready and trigger `submit_installation`.

## Retrieved Lessons
- **Sequential installation**: Follow the order of installations to avoid voiding the image (e.g., install Preview before Print if dependencies exist).  
- **Dependency validation**: Ensure no missing prerequisites for `install_print` (e.g., layout_ready, font_ready) are unmet.  

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm available outputs.  
2. **Install Preview**: If `preview_ready` is not in `available_outputs`, execute `install_preview`.  
3. **Install Print**: If `print_ready` is not in `available_outputs`, execute `install_print`.  
4. **Submit**: Once `export_ready`, `preview_ready`, and `print_ready` are confirmed, use `submit_installation`.  

## Cautions
- Avoid installing components already ready (e.g., `export_ready`) to prevent voiding the image.  
- Ensure work units are allocated efficiently for required installations.  
- If `install_print` fails due to missing prerequisites, re-evaluate dependencies (e.g., `layout_ready`, `font_ready`).  
- Submit only when all required outputs are confirmed as ready.