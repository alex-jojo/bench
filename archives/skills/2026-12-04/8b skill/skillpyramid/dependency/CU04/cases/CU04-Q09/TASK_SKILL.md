# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation task requirements while adhering to dependency rules and resource constraints.

## Possible Strategies
1. **Verify Starting Stock**: Confirm that `export_ready` is already present in `starting_stock`. 
2. **Install Missing Components**: Install `preview_ready` and `print_ready` using their respective tools. 
3. **Prerequisite Validation**: Ensure no missing dependencies for `preview` or `print` (e.g., `runtime_ready` is already available). 
4. **Submission**: Submit the work order only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.

## Retrieved Lessons
- **Dependency Order**: Install components in an order that avoids voiding the image (e.g., install `preview` and `print` after ensuring prerequisites like `runtime_ready` are met). 
- **Resource Management**: Use remaining work units efficiently (11 units available, 13 calls allowed). 
- **Submission Condition**: Submit only when all required outputs are explicitly listed in `available_outputs`.

## Execution Checklist
1. **Check Starting Stock**: Confirm `export_ready` is already present. 
2. **Install Preview**: Use `install_preview` to produce `preview_ready`. 
3. **Install Print**: Use `install_print` to produce `print_ready`. 
4. **Validate Outputs**: Ensure `preview_ready` and `print_ready` are in `available_outputs` before submission. 
5. **Submit Installation**: Use `submit_installation` once all required outputs are ready. 

## Cautions
- **Avoid Redundant Installs**: Do not reinstall components already in `starting_stock` (e.g., `export_ready`). 
- **Prerequisite Checks**: Ensure `runtime_ready` is available before installing `preview` or `print`. 
- **Monitor Resources**: Track remaining work units and calls to avoid exceeding limits. 
- **No Unlisted Components**: Only install components explicitly required by the task (`export`, `preview`, `print`). 

Current observations and environment feedback always override this skill.