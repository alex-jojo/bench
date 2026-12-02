# Export and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to meet the target of having both `export_ready` and `print_ready` outputs available, using prerequisite validation and resource management.

## Possible Strategies
1. Validate that `export_ready` and `print_ready` are not already present in `available_outputs`
2. Confirm all prerequisites for Export and Print are satisfied using `inspect`
3. Install components in dependency-validated order to avoid image voiding
4. Submit when both required outputs are available

## Retrieved Lessons
- Use `prerequisite-validation-installation` to ensure sequential installation with dependency checks
- Validate `layout_ready` is present for `print_ready` (already in starting_stock)
- Track work units (11 available) and remaining calls (13 available)

## Execution Checklist
1. **Initial Inspection**:  
   - Use `inspect` to confirm `export_ready` and `print_ready` are not in `available_outputs`  
   - Verify `layout_ready` (required for `print_ready`) is present in starting_stock  

2. **Install Export**:  
   - Execute `install_export` to produce `export_ready`  
   - Consumes 1 work unit (remaining: 10)  

3. **Install Print**:  
   - Execute `install_print` to produce `print_ready`  
   - Consumes 1 work unit (remaining: 9)  

4. **Final Submission**:  
   - Use `submit_installation` when both `export_ready` and `print_ready` are in `available_outputs`  
   - Confirm no prerequisites were missing during installation  

## Cautions
- Installing without validated prerequisites voids the image (e.g., missing `layout_ready` for `print_ready`)  
- Work units are limited (11 available) - do not exceed this  
- Remaining calls are limited (13 available) - optimize installation order to avoid call exhaustion  
- Reordering installations is allowed only if dependencies remain satisfied  
Current observations and environment feedback always override this skill.