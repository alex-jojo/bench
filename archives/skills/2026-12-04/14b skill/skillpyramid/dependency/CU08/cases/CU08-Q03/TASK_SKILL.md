# Print Installation Prerequisite Check  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install the Print component (`print_ready`) while validating sequential dependencies and avoiding image voiding, given starting_stock includes `glyph_ready` and `runtime_ready`.  

## Possible Strategies  
1. Use shared prerequisite validation to confirm no unmet dependencies exist for `print_ready`.  
2. Install `print_ready` only after verifying all prerequisites are satisfied.  
3. Submit when `print_ready` is explicitly listed in `available_outputs`.  

## Retrieved Lessons  
- **prerequisite-validation-sequential-dependency-management**: Validate dependencies sequentially to avoid irreversible failures.  
- **print-installation-prerequisite-check**: Prior failures indicate `print_ready` may require unlisted prerequisites (e.g., `layout_ready`, `export_ready`).  
- **component-installation-prerequisite-management**: Delegation to shared validation ensures no redundant installations.  

## Execution Checklist  
1. **Inspect** the current image to confirm `glyph_ready` and `runtime_ready` are already present in `available_outputs`.  
2. **Check for unlisted prerequisites**: Use `inspect` to identify if additional components (e.g., `layout_ready`, `export_ready`) are required for `print_ready` (based on prior failure patterns).  
3. **Install missing dependencies**: If prerequisites are identified, install them in sequential order using tools like `install_layout` or `install_export` (if applicable).  
4. **Install Print**: Execute `install_print` only after all prerequisites are confirmed.  
5. **Submit**: Use `submit_installation` when `print_ready` is explicitly listed in `available_outputs`.  

## Cautions  
- Installing `print_ready` without confirming all prerequisites may void the image. Always use `inspect` first.  
- Do not assume dependencies beyond those explicitly stated in `starting_stock` without verification.  
- If `inspect` reveals insufficient resources (e.g., work_units), prioritize critical dependencies before proceeding.  

Current observations and environment feedback always override this skill.