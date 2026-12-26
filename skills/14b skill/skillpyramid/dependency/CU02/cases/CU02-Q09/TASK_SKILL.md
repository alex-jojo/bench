# Export, Preview, and Print Installation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install the Preview and Print components on a workstation where Export is already provisioned, ensuring all required outputs (export_ready, preview_ready, print_ready) are ready for submission.  

## Possible Strategies  
1. Verify that export_ready is already present in starting_stock.  
2. Check if preview_ready and print_ready are already available via inspection.  
3. Install missing components (preview and print) in sequence, prioritizing minimal work unit usage.  
4. Submit only when all three required outputs are confirmed ready.  

## Retrieved Lessons  
- **runtime-installation-prerequisite**: Confirms that the foundational Runtime component is already present in starting_stock, eliminating the need for additional installation.  
- **dependency-cu02-cu02-r08**: Highlights that Layout and Runtime dependencies are already satisfied, allowing direct installation of Preview and Print.  
- **dependency-cu02-cu02-r01**: Demonstrates that Export is already provisioned per starting_stock, avoiding redundant installation.  

## Execution Checklist  
1. **Inspect** the current available_outputs to confirm export_ready is present and preview_ready/print_ready are missing.  
2. **Install Preview** using `install_preview` (consumes 1 work unit and 1 call).  
3. **Install Print** using `install_print` (consumes 1 work unit and 1 call).  
4. **Submit** via `submit_installation` when all three required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs.  

## Cautions  
- Do not reinstall `export_ready` as it is already present in starting_stock.  
- Verify component installation order to avoid resource exhaustion (e.g., ensure no redundant installations).  
- Submit only when all three required outputs are confirmed ready; premature submission will fail.  

Current observations and environment feedback always override this skill.