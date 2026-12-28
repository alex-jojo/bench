# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation to achieve the target output of having both ready for use, following dependency rules and work unit constraints.

## Possible Strategies
1. **Verify Availability**: Use `inspect` to confirm Export and Print are not already ready (as they are not in the starting stock).
2. **Install Required Components**: Install Export and Print in any order since they have no dependencies.
3. **Submit Once Ready**: Submit the work order only when both components are confirmed as ready.

## Retrieved Lessons
- **Dependency Management**: Use `component-installation-pattern-with-dependency-chains` to ensure no missing prerequisites (though Export/Print have no dependencies).
- **Sequence Ordering**: Follow `component-installation-sequence-with-dependency-chains` for ordered installations, though this is not strictly required here.
- **Starting Stock Verification**: Use `dependency-cu02-cu02-r18` to confirm Export/Print are not in the initial stock.

## Execution Checklist
1. **Inspect Current State**:  
   - Use `inspect` to verify `export_ready` and `print_ready` are not present in `available_outputs`.  
   - Confirm work units (11) and release candidates (1) are sufficient for installations.  

2. **Install Export**:  
   - If `export_ready` is not present, execute `install_export` to produce `export_ready`.  

3. **Install Print**:  
   - If `print_ready` is not present, execute `install_print` to produce `print_ready`.  

4. **Submit Work Order**:  
   - Once both `export_ready` and `print_ready` are confirmed in `available_outputs`, use `submit_installation` to finalize the task.  

## Cautions
- **Avoid Voiding the Image**: Do not install components that are already ready (e.g., `export_ready` or `print_ready`).  
- **Work Unit Constraints**: Ensure sufficient work units (11) are available for installations.  
- **Single-Use Rule**: Installing a component with missing prerequisites (e.g., a hidden dependency) voids the image.  
- **Order Flexibility**: While Export and Print have no dependencies, follow the sequence outlined in the starting stock for consistency.  

Current observations and environment feedback always override this skill.