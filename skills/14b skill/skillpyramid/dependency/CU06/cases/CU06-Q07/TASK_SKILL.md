# Export and Print Installation Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install the Export and Print components on a workstation with no pre-existing outputs, ensuring all prerequisites are met and minimizing calls to achieve the required outputs.  

## Possible Strategies  
1. **Inspect** the current state to confirm no pre-existing outputs.  
2. **Install Export** and **Print** in sequence, ensuring no missing prerequisites.  
3. **Verify** both outputs are ready via inspection.  
4. **Submit** immediately upon achieving the required outputs.  

## Retrieved Lessons  
- **sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation**: Emphasizes installing components in sequence, verifying prerequisites, and submitting immediately.  
- **dependency-cu06-cu06-r13**: Suggests Print may require prior installation of Runtime, Glyph, Font, Text, Layout, and Raster.  
- **dependency-cu06-cu06-r20**: Highlights the importance of minimizing calls by installing only necessary components.  

## Execution Checklist  
1. **Inspect** the available outputs to confirm no pre-existing `export_ready` or `print_ready`.  
2. **Install Export** using `install_export` if not already ready.  
3. **Install Print** using `install_print` if not already ready.  
4. **Inspect** again to verify both `export_ready` and `print_ready` are present.  
5. **Submit** using `submit_installation` when both outputs are confirmed.  

## Cautions  
- Installing components without verifying prerequisites will void the image irreversibly.  
- Each installation is single-use and cannot be retried.  
- Submit only when both required outputs are confirmed to avoid invalid_action_format.  
- If installation fails due to missing prerequisites, do not attempt further installations.  

Current observations and environment feedback always override this skill.