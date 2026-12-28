# Install Export and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in sequence to achieve the required outputs without voiding the work order through unnecessary installations.

## Possible Strategies
1. Install the Export component directly as it is required.  
2. Install the Print component directly after Export, as it is also required.  
3. Avoid installing any non-required components to prevent work order voiding.  

## Retrieved Lessons
- **installation-sequence-with-prereq-validation**: Ensure components are installed in the correct order with prerequisite validation.  
- **dependency-cu03-cu03-r14**: Do not install non-required components without prerequisites to prevent irreversible failure.  

## Execution Checklist
1. **Inspect** the current state to confirm no prerequisites are missing for Export or Print.  
2. **Install Export** using `install_export` to produce `export_ready`.  
3. **Verify** `export_ready` is in `available_outputs`.  
4. **Install Print** using `install_print` to produce `print_ready`.  
5. **Verify** `print_ready` is in `available_outputs`.  
6. **Submit** using `submit_installation` when both outputs are confirmed.  

## Cautions
- Only install **Export** and **Print**; avoid other components unless explicitly required.  
- Ensure work units are sufficient for two installations (each costs 1 work unit).  
- Do not attempt to install non-required components (e.g., PDF, Font) as it voids the work order.  
- Submit only when both `export_ready` and `print_ready` are confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.