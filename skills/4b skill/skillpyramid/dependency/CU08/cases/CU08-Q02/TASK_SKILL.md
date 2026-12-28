# Install Export for Ready

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required `export_ready` output when it is not already present in the starting stock.

## Possible Strategies
- Directly install the `install_export` tool to produce `export_ready`, as it is not included in the starting stock.
- Verify that `export_ready` is not already present in `available_outputs` before installation.

## Retrieved Lessons
- **install-single-component**: Installs a single component (e.g., `install_export`) without requiring prior installations, ensuring no unnecessary dependencies.
- **dependency-based-installation-sequence**: Ensures correct installation order when dependencies exist, though no dependencies are required for `export_ready`.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm `export_ready` is not already present.  
   - If `export_ready` is already ready, the skill ends successfully.  
   - If not, proceed to install `export_ready`.  

2. **Install** the `install_export` tool to produce `export_ready`.  
   - This action consumes one work unit and one release candidate.  

3. **Submit** the work image using `submit_installation` once `export_ready` is confirmed in `available_outputs`.  

## Cautions
- Installing a component that is already ready (e.g., `export_ready`) will void the image and end the order.  
- Ensure `install_export` is only used when `export_ready` is not already present in `available_outputs`.  
- Submit only when all requested outputs (including `export_ready`) are confirmed as ready.  

Current observations and environment feedback always override this skill.