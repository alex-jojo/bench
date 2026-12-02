# Preview Installation Workstation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` and submit the work order successfully.

## Possible Strategies
1. **Verify Prerequisites**: Confirm `runtime_ready` (already in starting_stock) and other implicit dependencies are met.
2. **Install Preview**: Use `install_preview` to produce `preview_ready` since it is the sole required output.
3. **Submit Order**: Finalize the work order once `preview_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Prerequisite Validation** (from `dependency-cu04-cu04-r08`): Ensure `runtime_ready` (present in starting_stock) is available before installing `preview`. Installing without it would void the image.
- **Sequential Installation** (from `dependency-cu04-cu04-r15`): While non-essential components like `font` or `layout` are present, focus only on `preview` as the required output.
- **Resource Management** (from `dependency-cu04-cu04-r01`): Use 1 work unit for `install_preview` (11 available), leaving sufficient units for potential retries.

## Execution Checklist
- **Step 1: Inspect**  
  Use `inspect` to confirm `preview_ready` is missing from `available_outputs` and `runtime_ready` is present.  
  *Check*: `preview_ready` not in `available_outputs` and `runtime_ready` is listed in `starting_stock`.

- **Step 2: Install Preview**  
  Execute `install_preview` to produce `preview_ready`.  
  *Check*: `preview_ready` is added to `available_outputs` after successful installation.

- **Step 3: Submit**  
  Use `submit_installation` once `preview_ready` is confirmed.  
  *Check*: `preview_ready` is explicitly listed in `available_outputs` before submission.

## Cautions
- **Prerequisite Risks**: If `runtime_ready` is missing, installation fails. Verify its presence in `starting_stock`.
- **Work Unit Limits**: Reserve at least 1 work unit for potential retries (11 available).
- **No Redundant Installs**: Avoid reinstalling `export_ready`, `font_ready`, or other components not required for `preview_ready`.
- **Submission Only When Ready**: Submit only after `preview_ready` is explicitly confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.