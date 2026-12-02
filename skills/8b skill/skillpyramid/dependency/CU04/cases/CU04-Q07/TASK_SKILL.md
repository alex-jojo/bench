# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve `export_ready` and `print_ready` outputs, fulfilling the workstation delivery target.

## Possible Strategies
1. Install required components directly without unnecessary prerequisites
2. Validate component availability after each installation
3. Submit only when both required outputs are explicitly listed

## Retrieved Lessons
- **Dependency Management**: From `dependency-cu04-cu04-r08`, installing components directly needed for the target output (Export/Print) without untested prerequisites minimizes risk.
- **Resource Efficiency**: From `dependency-cu04-cu04-r15`, prioritize required outputs while managing work units (11 available).
- **Submission Validation**: From `dependency-cu04-cu04-r01`, submit only when all requested outputs (`export_ready`, `print_ready`) are explicitly available.

## Execution Checklist
1. **Initial Inspection**:  
   - Use `inspect` to confirm no pre-installed components (`available_outputs` is empty)  
   - Verify `work_units` ≥ 2 (11 available)  

2. **Install Export**:  
   - Execute `install_export`  
   - Check `available_outputs` includes `export_ready`  
   - Consume 1 work unit  

3. **Install Print**:  
   - Execute `install_print`  
   - Check `available_outputs` includes `print_ready`  
   - Consume 1 work unit  

4. **Final Validation**:  
   - Re-inspect `available_outputs` to confirm both `export_ready` and `print_ready`  
   - Ensure no missing prerequisites (no errors reported)  

5. **Submit Installation**:  
   - Execute `submit_installation`  
   - Confirm submission succeeds with both outputs listed  

## Cautions
- **Prerequisite Risks**: If `install_export` or `install_print` fails, verify if unlisted dependencies (e.g., `runtime_ready`) are required, though the task does not specify them.  
- **Work Unit Limits**: With 11 units, 2 installations are safe, leaving 9 units for potential retries.  
- **Order Flexibility**: While `install_export` is often installed last in other workflows, this task requires both outputs, so parallel installation is valid.  
- **Submission Safety**: Only submit when both outputs are explicitly listed in `available_outputs` to avoid voiding the image.  

Current observations and environment feedback always override this skill.