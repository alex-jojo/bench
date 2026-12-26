# Export, Preview, and Print Installation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install the required components (Export, Preview, Print) on a workstation, leveraging existing outputs and dependency validation to avoid irreversible failures.  

## Possible Strategies  
1. **Verify Current State**: Use `inspect` to confirm which components are already ready (e.g., Export is already present).  
2. **Install Missing Components**: Install Preview and Print in dependency-compliant order.  
3. **Submit**: Confirm all required outputs are ready before submission.  

## Retrieved Lessons  
- **dependency-cu04-cu04-r14**: Print requires prerequisite validation via the shared dependency chain process.  
- **dependency-chain-installation-process**: Use sequential installation with prerequisite checks to avoid image voids.  

## Execution Checklist  
1. **Confirm Current State**:  
   - Use `inspect` to verify `export_ready` is present (already in starting_stock).  
   - Confirm `preview_ready` and `print_ready` are missing.  

2. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Ensure no prerequisites are missing (e.g., `layout_ready` or `pdf_ready` are already present).  

3. **Install Print**:  
   - Execute `install_print` to produce `print_ready`.  
   - Use the shared dependency chain process to validate prerequisites (e.g., `preview_ready` and other foundational components).  

4. **Submit**:  
   - Use `submit_installation` only when `export_ready`, `preview_ready`, and `print_ready` are all explicitly ready in `available_outputs`.  

## Cautions  
- **Avoid Redundant Installs**: Do not reinstall `export_ready` (already present) to prevent image void.  
- **Validate Dependencies**: Ensure `preview_ready` is installed before `print_ready` to avoid missing prerequisites.  
- **Work Unit Efficiency**: Optimize order to minimize calls (e.g., install Preview first, then Print).  

Current observations and environment feedback always override this skill.