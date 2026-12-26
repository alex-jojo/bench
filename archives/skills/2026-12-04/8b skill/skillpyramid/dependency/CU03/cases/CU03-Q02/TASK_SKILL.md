# Install Export and Submit Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to produce `export_ready` and submit the workstation when all required outputs are available.

## Possible Strategies
1. Verify `export_ready` is not already present in `available_outputs`
2. Install `export_ready` using `install_export` tool
3. Submit the workstation using `submit_installation` after confirming `export_ready` is available

## Retrieved Lessons
- Use the `inspect` tool to verify component availability and resource status before installation (from `dependency-cu03-cu03-r12`)
- Ensure no missing prerequisites for installation (from `install-runtime-and-glyph` foundation pattern)
- Submit only when all required outputs are ready (from `dependency-cu03-cu03-r13` submission guidance)

## Execution Checklist
1. **Verify Export Readiness**:  
   - Check `available_outputs` contains `export_ready`  
   - Confirm `remaining_work_units` ≥ 1 for installation  

2. **Install Export Component**:  
   - Execute `install_export` to produce `export_ready`  
   - Verify `export_ready` appears in `available_outputs` after installation  

3. **Submit Workstation**:  
   - Confirm `export_ready` is in `available_outputs`  
   - Execute `submit_installation` to finalize the work order  

## Cautions
- Do not install `export_ready` if prerequisites are missing (even though none are specified for this component)  
- Ensure sufficient work units remain for installation (11 available initially)  
- Submit only when `export_ready` is confirmed in `available_outputs`  
- Avoid installing unnecessary components that could void the image  

Current observations and environment feedback always override this skill.