# Export and Preview Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs Export and Preview components with prerequisite validation to ensure image integrity and meet the target outputs of `export_ready` and `preview_ready`.

## Possible Strategies
1. **Dependency Validation**: Use `inspect` to confirm starting_stock and available_outputs.
2. **Sequential Installation**: Install required components in validated order, leveraging shared prerequisite checks.
3. **Work Unit Management**: Track remaining work_units to ensure installation feasibility.

## Retrieved Lessons
- **Prerequisite Validation**: Ensures components are installed only after dependencies are met (e.g., `font_ready` for `export_ready`, `runtime_ready` for `preview_ready`).
- **Dependency Chain Enforcement**: Reorders installations only if dependencies are explicitly satisfied.
- **Work Unit Constraints**: Each installation consumes one work unit; insufficient units prevent further steps.

## Execution Checklist
1. **Inspect Initial State**  
   - Use `inspect` to confirm `available_outputs` contains `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready` (from `starting_stock`).  
   - Verify `work_units` (11 remaining) and `remaining_calls` (13) are sufficient for installation steps.

2. **Install Export Component**  
   - Execute `install_export` to produce `export_ready`.  
   - **Prerequisite Check**: `font_ready` (already present) is validated via `inspect`.  
   - **Work Unit Cost**: 1 unit (remaining: 10).

3. **Install Preview Component**  
   - Execute `install_preview` to produce `preview_ready`.  
   - **Prerequisite Check**: `runtime_ready` (already present) is validated via `inspect`.  
   - **Work Unit Cost**: 1 unit (remaining: 9).

4. **Submit Installation**  
   - Use `submit_installation` only when both `export_ready` and `preview_ready` are in `available_outputs`.  
   - Confirm no prerequisites are missing and `remaining_calls` (12) allow submission.

## Cautions
- **Prerequisite Failures**: Installing `export_ready` or `preview_ready` without validated dependencies voids the image.  
- **Work Unit Limits**: Insufficient units (≤0) prevent installation steps.  
- **Independent Reordering**: Allowed only if dependencies (e.g., `font_ready` for `export_ready`) are explicitly satisfied.  
- **Submission Timing**: Submit only after both target outputs are confirmed in `available_outputs`.