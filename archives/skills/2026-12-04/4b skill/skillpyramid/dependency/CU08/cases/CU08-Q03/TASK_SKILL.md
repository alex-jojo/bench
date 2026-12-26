# Install Print for Required Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required print_ready state in the workstation, leveraging existing starting stock and work unit constraints.

## Possible Strategies
1. Confirm that the Print component is not already ready via inspection.  
2. Install the Print component directly, as it is supplier-locked and has no stated dependencies beyond the starting stock.  
3. Submit the installation once Print is confirmed as ready.  

## Retrieved Lessons
- **Sequential Component Installation Schema**: Directly install isolated components (like Print) when no dependencies are required, ensuring minimal steps.  
- **Dependency-CU08-CU08-R19**: Verify that starting stock constraints (e.g., glyph_ready and runtime_ready) do not interfere with installing new components.  

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `print_ready` is not already in `available_outputs`.  
2. **Install Print**: If not ready, execute `install_print` to unlock `print_ready`.  
3. **Submit**: Once `print_ready` is confirmed, use `submit_installation` to finalize the work order.  

## Cautions
- **No Redundant Installations**: Avoid installing components already in starting stock (e.g., `glyph_ready`, `runtime_ready`).  
- **Work Unit Constraints**: Ensure sufficient work units remain before installing Print.  
- **Single-Use Installation**: Installing Print without prerequisites is allowed as it is supplier-locked, but void the image if prerequisites are missing.  
- **Submission Requirement**: Submit only when `print_ready` is confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.