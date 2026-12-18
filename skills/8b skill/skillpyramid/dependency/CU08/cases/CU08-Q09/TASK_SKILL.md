# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to fulfill the workstation delivery requirement, ensuring all three outputs (`export_ready`, `preview_ready`, `print_ready`) are available.

## Possible Strategies
1. Verify existing components via inspection
2. Install missing components in dependency order
3. Submit when all required outputs are ready

## Retrieved Lessons
- **sequential-component-installation**: Ensures foundational components are installed first (though not required here since many are already present)
- **dependency-cu08-cu08-r02**: Demonstrates export installation sequence with shared dependencies
- **dependency-cu08-cu08-r13**: Shows print installation after shared components

## Execution Checklist
1. **Inspect available_outputs** to confirm `export_ready`, `preview_ready`, and `print_ready` status
   - Use `inspect` tool to check current state
2. **Install missing components**:
   - If `preview_ready` is missing, execute `install_preview`
   - If `print_ready` is missing, execute `install_print`
3. **Submit installation** when all three required outputs are confirmed ready:
   - Use `submit_installation` tool

## Cautions
- Installing already-ready components (like `export_ready`) will void the image
- Ensure `preview_ready` and `print_ready` are not already present before installation
- Work units are limited (11 available), so prioritize critical installations
- Do not install components with missing prerequisites (e.g., `print_ready` requires `layout_ready` which is already present)

Current observations and environment feedback always override this skill.