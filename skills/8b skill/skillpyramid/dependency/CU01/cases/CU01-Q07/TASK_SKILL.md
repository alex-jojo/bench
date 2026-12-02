# Export and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` and `print_ready` components on an empty workstation image, ensuring all prerequisites are met before installation.

## Possible Strategies
1. Install the `runtime` component as a prerequisite for both `print` and `export` installations.
2. Install `print` after confirming `runtime` is ready.
3. Install `export` directly if no additional prerequisites are required.
4. Submit the installation once both target outputs are confirmed.

## Retrieved Lessons
- **runtime-installation**: Installs `runtime_ready` as a foundational prerequisite for dependent components.
- **dependency-cu01-cu01-r14**: Confirms `print_ready` requires `runtime_ready` and avoids unnecessary component installations.

## Execution Checklist
- **Step 1**: Use `inspect` to confirm no components are available in `available_outputs`.  
- **Step 2**: Execute `install_runtime` to produce `runtime_ready`.  
- **Step 3**: Use `inspect` to verify `runtime_ready` is in `available_outputs`.  
- **Step 4**: Execute `install_print` to produce `print_ready`.  
- **Step 5**: Use `inspect` to confirm `print_ready` is available.  
- **Step 6**: Execute `install_export` to produce `export_ready`.  
- **Step 7**: Use `inspect` to confirm both `export_ready` and `print_ready` are in `available_outputs`.  
- **Step 8**: Execute `submit_installation` to finalize the work order.

## Cautions
- **Prerequisite validation**: Installing `print` or `export` without `runtime_ready` voids the image.  
- **Work unit limits**: This workflow consumes 3 work units (1 for `runtime`, 1 for `print`, 1 for `export`), leaving 8 units remaining.  
- **No starting components**: All installations are required since `starting_stock` contains no ready outputs.  
- **Single-use rule**: Reinstalling any component after it is already ready ends the order.  

Current observations and environment feedback always override this skill.