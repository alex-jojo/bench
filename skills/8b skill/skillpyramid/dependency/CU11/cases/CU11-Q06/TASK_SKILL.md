# Install Export, Preview, and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation's target requirements while managing work units and call limits.

## Possible Strategies
1. Verify runtime_ready is available (already in starting_stock)
2. Install export_ready, preview_ready, and print_ready components in parallel if dependencies are satisfied
3. Confirm all required outputs are complete before submission

## Retrieved Lessons
- **Runtime Prerequisite**: All three components require runtime_ready, which is already available from starting_stock
- **Component Independence**: Export, Preview, and Print can be installed independently after runtime is confirmed
- **Resource Management**: Each installation consumes 1 work unit and 1 call, with 11 work units and 13 calls available

## Execution Checklist
1. **Inspect Initial State**: 
   - Confirm `runtime_ready` is in `available_outputs` (already present)
   - Verify `font_ready` and `glyph_ready` are in `available_outputs` (from starting_stock)
   - Check work_units (11) and remaining_calls (13) are sufficient for 3 installations

2. **Install Export Component**:
   - Use `install_export` tool
   - Confirm `export_ready` appears in `available_outputs`
   - Consume 1 work unit and 1 call

3. **Install Preview Component**:
   - Use `install_preview` tool
   - Confirm `preview_ready` appears in `available_outputs`
   - Consume 1 work unit and 1 call

4. **Install Print Component**:
   - Use `install_print` tool
   - Confirm `print_ready` appears in `available_outputs`
   - Consume 1 work unit and 1 call

5. **Final Verification**:
   - Check `export_ready`, `preview_ready`, and `print_ready` are all in `available_outputs`
   - Ensure work_units (8 remaining) and remaining_calls (10) are sufficient

6. **Submit Installation**:
   - Use `submit_installation` tool
   - Confirm submission succeeds when all required outputs are ready

## Cautions
- **Prerequisite Enforcement**: Installing any component with missing prerequisites (e.g., runtime_ready not present) will void the image
- **Resource Limits**: 11 work units and 13 calls are available - 3 installations will consume 3 work units and 3 calls
- **Starting Stock**: `font_ready` and `glyph_ready` are already present but not required for the target components
- **Independent Installations**: Components can be installed in any order as long as prerequisites are met
- **Submission Condition**: Only submit when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`