# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs the Export, Preview, and Print components on the work image when they are not already present in `available_outputs`, ensuring all prerequisites are met before installation.

## Possible Strategies
1. **Verify Missing Components**: Confirm `preview_ready` and `print_ready` are missing from `available_outputs` using `inspect`.
2. **Install Preview**: Install `preview_ready` directly since no prerequisites are required (based on starting stock and task requirements).
3. **Install Print**: Install `print_ready` after validating `layout_ready` is present (already in starting stock).
4. **Submit Installation**: Finalize the work order once all required outputs are confirmed in `available_outputs`.

## Retrieved Lessons
- **Prerequisite Validation**: Use the shared `prerequisite-validation-installation` framework to ensure dependencies are met before installation (e.g., `layout_ready` for `print_ready`).
- **Dependency Chain**: Install `print_ready` only after confirming `layout_ready` is in `available_outputs` (already satisfied by starting stock).
- **Work Unit Management**: Track remaining work units (11 available) and ensure installations do not exceed resource limits.

## Execution Checklist
- **Step 1: Inspect Initial State**  
  Use `inspect` to confirm `preview_ready` and `print_ready` are missing from `available_outputs`.  
  **Check**: `preview_ready` not in `available_outputs` → proceed.  
  **Check**: `print_ready` not in `available_outputs` → proceed.  

- **Step 2: Install Preview Component**  
  Execute `install_preview` to install `preview_ready`.  
  **Prerequisite**: No dependencies required (based on task context).  
  **Work Unit Cost**: 1 unit (remaining: 10).  

- **Step 3: Install Print Component**  
  Execute `install_print` to install `print_ready`.  
  **Prerequisite**: Confirm `layout_ready` is in `available_outputs` (already present from starting stock).  
  **Work Unit Cost**: 1 unit (remaining: 9).  

- **Step 4: Submit Installation**  
  Execute `submit_installation` only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are in `available_outputs`.  
  **Validation**: Ensure no prerequisites were missing during installation.  

## Cautions
- **Avoid Redundant Installations**: Installing already-ready components (e.g., `export_ready`) voids the image.  
- **Prerequisite Failures**: If `print_ready` fails, verify `layout_ready` is still present and work units are sufficient.  
- **Resource Limits**: Remaining work units (11) must cover all installations (2 units used for `preview` and `print`).  
- **Order Flexibility**: Independent installations may be reordered if dependencies are satisfied, but prioritize `layout_ready` for `print_ready`.  

Current observations and environment feedback always override this skill.