# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in sequence to fulfill the workstation's target output requirements, ensuring no prerequisites are missing and resources are managed efficiently.

## Possible Strategies
1. Install the Export component first, as it is directly required for the target output.  
2. Install the Print component next, as it is also directly required.  
3. Verify both components are ready before submission.  

## Retrieved Lessons
- **Component Installation Sequencing**: Install components in order, ensuring no missing prerequisites (no dependencies between Export and Print in this case).  
- **Resource Management**: Track work units and release candidates to avoid exceeding limits.  
- **Single-Use Installation**: Install only components that are not already ready.  

## Execution Checklist
1. **Inspect Current State**: Confirm no components (e.g., `export_ready`, `print_ready`) are already ready.  
2. **Install Export**: Use `install_export` to produce `export_ready`.  
3. **Install Print**: Use `install_print` to produce `print_ready`.  
4. **Verify Readiness**: Ensure both `export_ready` and `print_ready` are present in `available_outputs`.  
5. **Submit Workstation**: Use `submit_installation` to finalize the work order once both outputs are confirmed.  

## Cautions
- **Prerequisite Checks**: Although no dependencies exist between Export and Print, ensure each component is installed only when unready.  
- **Resource Limits**: Monitor `work_units` (start with 11) and `release_candidates` (only 1 available) to avoid exceeding limits.  
- **Submission Timing**: Submit only after both `export_ready` and `print_ready` are confirmed.  
- **Invalid Actions**: Avoid installing components that are already ready or lack prerequisites, as this voids the image.  

Current observations and environment feedback always override this skill.