# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the target output requirements, ensuring all prerequisites are met before installation.

## Possible Strategies
1. Verify existing components from starting_stock (export_ready is already present)
2. Install missing components (preview_ready and print_ready) in dependency-aware order
3. Submit installation when all required outputs are ready

## Retrieved Lessons
- **Runtime Prerequisite**: The `runtime_ready` component is already present in starting_stock, satisfying prerequisites for Preview and Print installations (from `runtime-installation` skill).
- **Preview Dependency**: Preview installation requires verification of dependencies (e.g., `layout_ready`, which is already present) before proceeding (from `dependency-cu05-cu05-r12`).
- **Single-Use Constraint**: Installing components with missing prerequisites voids the image, so careful validation is required (from `dependency-cu05-cu05-r08`).

## Execution Checklist
1. **Inspect Initial State**:  
   - Confirm `export_ready` is in `available_outputs` (from starting_stock)  
   - Verify `preview_ready` and `print_ready` are missing  

2. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`  
   - Ensure `layout_ready` (already present) and `runtime_ready` (already present) are in `available_outputs`  

3. **Install Print**:  
   - Execute `install_print` to produce `print_ready`  
   - Confirm no missing prerequisites (no explicit dependencies documented in this task)  

4. **Submit Installation**:  
   - Execute `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`  

## Cautions
- **Prerequisite Validation**: Always verify `available_outputs` via `inspect` before installing components to avoid irreversible failures.  
- **Resource Management**: Each installation consumes 1 work unit (total 2 units for preview/print). Remaining work units: 11 → 9 after installation.  
- **Single-Use Constraint**: Installing a component already in `available_outputs` or with missing prerequisites voids the image.  
- **Submission Timing**: Submit only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed.  

Current observations and environment feedback always override this skill.