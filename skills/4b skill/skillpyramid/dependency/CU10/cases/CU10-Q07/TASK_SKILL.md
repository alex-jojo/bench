# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation to meet the required output of `export_ready` and `print_ready`, using available resources and ensuring no unnecessary installations.

## Possible Strategies
1. Install the Export component first, as it is explicitly required for the target.  
2. Install the Print component next, as it is also required.  
3. Submit the installation only after both components are confirmed as ready.  

This strategy leverages the `sequential-component-installation-with-dependency-chains` framework for ordered installation and avoids dependencies not explicitly tied to the required outputs.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: Install components in sequence, ensuring no missing prerequisites (e.g., no dependencies between Export and Print in this case).  
- **dependency-cu10-cu10-r03**: Manage resources (work units) efficiently, as each installation consumes one unit.  
- **dependency-cu10-cu10-r14**: Verify that no hidden prerequisites exist for Print (e.g., `text_ready` or `runtime_ready`), as the starting stock has no pre-installed components.  

## Execution Checklist
1. **Inspect the current state** to confirm no pre-installed components (as per `starting_stock`).  
2. **Install `install_export`** to produce `export_ready`.  
3. **Verify `export_ready` is in `available_outputs`** before proceeding.  
4. **Install `install_print`** to produce `print_ready`.  
5. **Confirm `print_ready` is in `available_outputs`**.  
6. **Submit the installation** using `submit_installation` only after both outputs are ready.  

**Note**: Do not install unnecessary components (e.g., `install_font`, `install_runtime`) unless they are explicitly required by the task.  

## Cautions
- **Resource limits**: Ensure work units are available before each installation (start with 11 units).  
- **Dependency checks**: If `print_ready` fails, verify that no hidden prerequisites (e.g., `text_ready`) are missing.  
- **Single-use installation**: Do not reinstall components or install with missing prerequisites, as this voids the image.  
- **Submission trigger**: Submit only when both `export_ready` and `print_ready` are explicitly present in `available_outputs`.  

Current observations and environment feedback always override this skill.