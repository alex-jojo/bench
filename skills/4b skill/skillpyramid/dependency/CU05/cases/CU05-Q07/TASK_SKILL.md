# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation to achieve the required outputs `export_ready` and `print_ready`.

## Possible Strategies
Install the Export and Print components in any order since no dependencies exist between them. After both are installed, submit the workstation when both outputs are confirmed.

## Retrieved Lessons
- **sequential-component-dependency-chain**: Apply when dependencies exist, but in this case, components are independent.
- **dependency-cu05-cu05-r15**: Manage resources (work units) to avoid exceeding limits.

## Execution Checklist
1. **Install Export component** using `install_export` tool.  
   - Confirm `export_ready` is added to `available_outputs`.  
2. **Install Print component** using `install_print` tool.  
   - Confirm `print_ready` is added to `available_outputs`.  
3. **Submit installation** using `submit_installation` tool only when both `export_ready` and `print_ready` are present in `available_outputs`.

## Cautions
- Avoid installing components already ready (no prerequisites missing).  
- Track work units to ensure sufficient resources for installations.  
- Submit only when both required outputs are confirmed to avoid voiding the image.  
- No dependencies exist between Export and Print, so order of installation is irrelevant.