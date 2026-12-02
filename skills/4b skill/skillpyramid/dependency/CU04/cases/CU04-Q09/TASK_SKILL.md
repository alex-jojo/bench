# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to achieve the required outputs (export_ready, preview_ready, print_ready) while respecting resource constraints and dependency rules.

## Possible Strategies
1. Confirm Export is already ready (as per starting_stock).  
2. Install Preview next, leveraging existing resources.  
3. Install Print after Preview, ensuring no prerequisites are missing.  
4. Submit once all required outputs are ready.

## Retrieved Lessons
- **Sequential Installation**: Install components in a validated order to avoid voiding the image.  
- **Dependency Checks**: Preview may require runtime_ready (already present), but no explicit dependencies are defined in the task.  

## Execution Checklist
1. **Inspect State**: Confirm `export_ready` is already present and no other prerequisites are missing.  
2. **Install Preview**: Use `install_preview` to produce `preview_ready`.  
3. **Install Print**: Use `install_print` to produce `print_ready`.  
4. **Submit**: Call `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed.  

## Cautions
- **Single-Use Rule**: Do not reinstall already ready components (e.g., `export_ready`).  
- **Resource Management**: Ensure work units are sufficient for installations (11 units available, 2 required for Preview and Print).  
- **Dependency Ambiguity**: If Preview requires unlisted prerequisites, installation may fail. Verify via `inspect` before proceeding.  

Current observations and environment feedback always override this skill.