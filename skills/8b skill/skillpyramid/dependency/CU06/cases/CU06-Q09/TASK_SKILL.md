# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation's target requirements while respecting dependency constraints and resource limits.

## Possible Strategies
1. Verify existing components from starting_stock
2. Install missing components in dependency-respecting order
3. Confirm all required outputs before submission

## Retrieved Lessons
- Use sequential dependency verification from `sequential-component-installation` to ensure prerequisite completeness
- Follow the validated chain: runtime → glyph → font → text → layout → pdf → export → preview → print
- Avoid installing duplicate components that could void the image

## Execution Checklist
1. **Verify Export Readiness**  
   - Check if `export_ready` is already in `available_outputs` (confirmed in starting_stock)
   - Skip installation if present

2. **Install Preview Component**  
   - Use `install_preview` tool  
   - Confirm `preview_ready` is produced  
   - Verify `available_outputs` includes `preview_ready`  
   - Cost: 1 work unit  

3. **Install Print Component**  
   - Use `install_print` tool  
   - Confirm `print_ready` is produced  
   - Verify `available_outputs` includes `print_ready`  
   - Cost: 1 work unit  

4. **Final Verification**  
   - Confirm `export_ready`, `preview_ready`, and `print_ready` are in `available_outputs`  
   - Ensure no missing prerequisites (e.g., `layout_ready`, `pdf_ready`)  
   - Check remaining work units (minimum 9 required)  

5. **Submit Installation**  
   - Use `submit_installation` tool  
   - End work order when all required outputs are confirmed  

## Cautions
- Do not install components with missing prerequisites (e.g., `preview_ready` requires `layout_ready` and `pdf_ready`)
- Avoid duplicate installations of `export_ready` (already in starting_stock)
- Monitor work unit count (11 available, 2 used for installations)
- Submit only when all requested outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed