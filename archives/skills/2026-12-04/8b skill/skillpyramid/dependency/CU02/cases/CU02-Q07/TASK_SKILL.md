# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target output requirements with minimal calls and work units.

## Possible Strategies
Install the required components in sequence, validate their readiness, and submit once both outputs are confirmed.

## Retrieved Lessons
- **Prioritize Required Components**: Focus on installing `export_ready` and `print_ready` directly as they are the target outputs. Avoid unnecessary installations of unrelated components like `font`, `layout`, or `raster` which consume work units without contributing to the required_output.
- **Dependency Validation**: Ensure no prerequisites are missing before installing each component. Since the starting stock has no ready components, both `export` and `print` can be installed directly.
- **Work Unit Efficiency**: Use only the required installations (`install_export` and `install_print`) to conserve work units and avoid irreversible failures from redundant steps.

## Execution Checklist
1. **Install Export Component**  
   - Use `install_export` to produce `export_ready`.  
   - Confirm `export_ready` appears in `available_outputs` after installation.  

2. **Install Print Component**  
   - Use `install_print` to produce `print_ready`.  
   - Confirm `print_ready` appears in `available_outputs` after installation.  

3. **Submit Workstation**  
   - Use `submit_installation` only when both `export_ready` and `print_ready` are in `available_outputs`.  
   - Ensure remaining work units (initial 11 → 9 after two installations) are sufficient for submission.  

## Cautions
- **No Hidden Dependencies**: The task assumes no prerequisites between `export` and `print`. Installing unrelated components (e.g., `font`, `layout`) risks voiding the image or wasting work units.  
- **Single-Use Installation**: Installing a component that is already ready or missing prerequisites permanently voids the image. Verify `export_ready` and `print_ready` are not already present before installation.  
- **Work Unit Limits**: Each installation consumes 1 work unit. With 11 units available, installing both components leaves 9 units, which is sufficient for submission.  

Current observations and environment feedback always override this skill.