# Print Component Installation with Runtime Prerequisites  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install the Print component (`print_ready`) on a workstation where `runtime_ready` is already present as a prerequisite, minimizing unnecessary installations and ensuring compliance with dependency rules.  

## Possible Strategies  
1. **Verify existing prerequisites**: Confirm `runtime_ready` is already in `starting_stock`.  
2. **Direct installation**: Install `print_ready` directly since no additional dependencies are indicated.  
3. **Submit immediately**: Once `print_ready` is confirmed in `available_outputs`, submit the work order.  

## Retrieved Lessons  
- **sequential-component-installation-with-runtime-prerequisites**: Ensures components are installed in dependency order, starting with `runtime_ready`.  
- **dependency-cu03-cu03-r14**: Highlights the risk of installing unrelated components (e.g., `pdf_ready`) which may have unmet prerequisites.  
- **dependency-cu03-cu03-r16**: Emphasizes validating prerequisites before installation to avoid image voiding.  

## Execution Checklist  
1. **Inspect** `available_outputs` to confirm `runtime_ready` is already present (from `starting_stock`).  
2. **Install Print component** using `install_print` (no other dependencies are required based on task context).  
3. **Submit** using `submit_installation` only when `print_ready` appears in `available_outputs`.  

## Cautions  
- Do not install components unrelated to `print_ready` (e.g., `export_ready`, `layout_ready`) as they may introduce untested dependencies.  
- Ensure `runtime_ready` is confirmed before proceeding; installing without it will void the image.  
- Submit only when `print_ready` is explicitly ready—do not assume it is achieved after installation.  

Current observations and environment feedback always override this skill.