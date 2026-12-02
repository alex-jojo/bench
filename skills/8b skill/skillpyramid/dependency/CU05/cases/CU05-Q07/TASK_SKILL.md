# Install Export and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to achieve `export_ready` and `print_ready` outputs, fulfilling the target requirement with minimal calls.

## Possible Strategies
1. Directly install `export_ready` and `print_ready` components since no dependencies are specified in the task
2. Verify initial state via inspection to confirm no pre-installed components
3. Execute installations in parallel to minimize calls
4. Submit when both required outputs are confirmed available

## Retrieved Lessons
- **Dependency Validation**: While some components require runtime (as seen in related skills), this task explicitly requires only Export and Print with no stated dependencies (per task_instruction)
- **Resource Management**: Each installation consumes 1 work unit (total 2 units for both components) from the available 11 work_units
- **Submission Criteria**: Must wait until both `export_ready` and `print_ready` are available before submitting (as per common_instructions)

## Execution Checklist
1. **Initial Inspection**: 
   - Use `inspect` to confirm no pre-installed components
   - Verify starting_stock has no ready outputs

2. **Install Export**: 
   - Execute `install_export` to produce `export_ready`
   - Confirm `export_ready` appears in `available_outputs`

3. **Install Print**: 
   - Execute `install_print` to produce `print_ready`
   - Confirm `print_ready` appears in `available_outputs`

4. **Submission**: 
   - Use `submit_installation` when both `export_ready` and `print_ready` are confirmed
   - Ensure no work units are exhausted (11 - 2 = 9 remaining)

## Cautions
- Assumes no hidden dependencies between Export/Print and other components
- Verify `available_outputs` via `inspect` before installation to avoid irreversible failures
- If either installation fails, the image is voided and the order ends (per common_instructions)
- Prioritize this workflow when required_output explicitly specifies only Export and Print readiness