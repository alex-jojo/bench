# Preview and Print Ready Confirmation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that the required outputs `preview_ready` and `print_ready` are already present in the workstation and submit the installation when both are confirmed.

## Possible Strategies
1. Use the `inspect` tool to confirm the availability of `preview_ready` and `print_ready` in the current image.
2. Submit the installation directly if both outputs are already ready, as no additional installations are required.

## Retrieved Lessons
- **Component Readiness Check**: Confirm that required outputs are already present in `available_outputs` before submission (from `component-installation-dependency-sequence-management`).
- **Direct Submission**: Submit the work order immediately when all required outputs are confirmed, as no further installations are needed (from `dependency-cu11-cu11-r17`).

## Execution Checklist
1. **Inspect Current State**:  
   - Use `inspect` to verify that `preview_ready` and `print_ready` are in `available_outputs`.  
   - Ensure no redundant installations are attempted (e.g., `install_preview` or `install_print`).

2. **Submit Installation**:  
   - If both `preview_ready` and `print_ready` are confirmed, execute `submit_installation` to finalize the work order.  
   - No installation steps are required, as the starting_stock already includes both outputs.

## Cautions
- **Avoid Redundant Installations**: Do not attempt to install `preview` or `print` again, as they are already ready. This would void the image.  
- **Immediate Submission**: Submit only when both required outputs are confirmed. Delaying submission may lead to unnecessary calls or work unit consumption.  
- **Environment Feedback**: Current observations confirm that `preview_ready` and `print_ready` are already present, so no further actions are needed.  

Current observations and environment feedback always override this skill.