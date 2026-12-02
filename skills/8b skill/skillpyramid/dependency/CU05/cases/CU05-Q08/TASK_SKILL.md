# Install Export and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target output requirements while validating prerequisites and managing work units efficiently.

## Possible Strategies
1. Verify that `export_ready` and `print_ready` are not already available in `available_outputs`.
2. Install `export_ready` if missing, ensuring prerequisites (runtime_ready, layout_ready) are already present.
3. Install `print_ready` if missing, as it has no listed dependencies.
4. Submit the installation once both required outputs are confirmed.

## Retrieved Lessons
- **Prerequisite Validation**: Ensure `runtime_ready` and `layout_ready` are present before installing `export_ready` (already satisfied from starting_stock).
- **Single-Use Constraint**: Avoid installing already-ready components to prevent image voiding.
- **Resource Management**: Use work units efficiently (11 available, 2 required for installation).

## Execution Checklist
1. **Check Availability**:  
   - Confirm `export_ready` is not in `available_outputs` via `inspect`.  
   - Confirm `print_ready` is not in `available_outputs` via `inspect`.  

2. **Install Export**:  
   - Execute `install_export` to produce `export_ready` (costs 1 work unit).  

3. **Install Print**:  
   - Execute `install_print` to produce `print_ready` (costs 1 work unit).  

4. **Submit Installation**:  
   - Execute `submit_installation` once both `export_ready` and `print_ready` are confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Failures**: If `export_ready` fails, verify `runtime_ready` and `layout_ready` are still present (they are from starting_stock).  
- **Work Unit Limits**: Ensure remaining work units (11) are sufficient for 2 installations (11 - 2 = 9 remaining).  
- **Independent Installations**: Reorder steps if needed, but ensure both components are installed successfully before submission.  

Current observations and environment feedback always override this skill.