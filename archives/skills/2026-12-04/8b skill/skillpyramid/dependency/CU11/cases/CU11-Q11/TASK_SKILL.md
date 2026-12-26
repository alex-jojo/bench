# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target workstation configuration, ensuring both `preview_ready` and `print_ready` are available for use.

## Possible Strategies
Install `preview_ready` and `print_ready` directly if prerequisites are met, then submit the completed workstation. Leverage existing `runtime_ready` from starting stock to avoid redundant installations.

## Retrieved Lessons
- **Prerequisite Validation**: Confirm `runtime_ready` is already present (from starting stock) before proceeding.  
- **Component Independence**: `preview_ready` and `print_ready` can be installed in parallel if no dependencies exist.  
- **Resource Management**: Track work units and remaining calls to avoid premature exhaustion.  

## Execution Checklist
1. **Inspect Current State**:  
   - Use `inspect` to verify `preview_ready` and `print_ready` are missing from `available_outputs`.  
   - Confirm `runtime_ready` is present (already in starting stock).  

2. **Install Missing Components**:  
   - If `preview_ready` is missing, execute `install_preview`.  
   - If `print_ready` is missing, execute `install_print`.  

3. **Verify Installation**:  
   - Re-inspect `available_outputs` to confirm both `preview_ready` and `print_ready` are now present.  

4. **Submit Workstation**:  
   - Use `submit_installation` once both required outputs are confirmed.  

## Cautions
- **No Redundant Installs**: Skip `install_runtime` since `runtime_ready` is already in starting stock.  
- **Prerequisite Checks**: Ensure no missing dependencies for `preview_ready` or `print_ready` (e.g., `layout_ready` or `text_ready` from starting stock).  
- **Work Unit Limits**: Installing two components costs 2 work units (remaining: 11 → 9). Always leave at least 1 work unit for verification.  

Current observations and environment feedback always override this skill.