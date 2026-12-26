# Product Delivery with Core Treatment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product using pre-existing treated and formed cores, activated joints, and required processing steps.

## Possible Strategies
1. **Verify Starting Stock**: Confirm the presence of `treated_core`, `formed_core`, and `activated_joint` from starting_stock.
2. **Assemble Unit**: Use `assemble_unit` to combine `formed_core` and `treated_core` into an assembled unit.
3. **Tune Unit**: Apply `tune_unit` to the assembled unit for quality assurance.
4. **Package Unit**: Use `package_unit` to prepare the tuned unit for delivery.
5. **Submit for Delivery**: Finalize with the `deliver` tool to submit the packaged product.

## Retrieved Lessons
- **Core Assembly**: `assemble_unit` requires `form_core` (already present) and `treat_core` (already present) as prerequisites (from dependency-w09-r13).
- **Joint Shaping**: `shape_joint` is not explicitly required here, as `activated_joint` is already present and may bypass this step (from dependency-w09-r04).
- **Delivery Workflow**: The `deliver` tool is the designated submission method for product delivery (from dependency-w09-r08).

## Execution Checklist
- **Step 1: Assemble Unit**  
  - **Action**: `assemble_unit`  
  - **Inputs**: `formed_core` (already present), `treated_core` (already present)  
  - **Output**: `output:assemble_unit`  
  - **Check**: Confirm `assemble_unit` is in `available_outputs` via `inspect`.

- **Step 2: Tune Unit**  
  - **Action**: `tune_unit`  
  - **Inputs**: `output:assemble_unit` (from previous step)  
  - **Output**: `output:tune_unit`  
  - **Check**: Verify `tune_unit` is in `available_outputs` via `inspect`.

- **Step 3: Package Unit**  
  - **Action**: `package_unit`  
  - **Inputs**: `output:tune_unit` (from previous step)  
  - **Output**: `output:package_unit`  
  - **Check**: Confirm `package_unit` is in `available_outputs` via `inspect`.

- **Step 4: Submit for Delivery**  
  - **Action**: `deliver`  
  - **Inputs**: `output:package_unit` (from previous step)  
  - **Output**: `delivered` (required target)  
  - **Check**: Use `deliver` tool to finalize and ensure submission success.

## Cautions
- **Prerequisite Checks**: Ensure all inputs (e.g., `formed_core`, `treated_core`) are present before executing each step. Missing prerequisites will scrap the workpiece.
- **Single-Use Constraints**: Avoid repeating tools like `assemble_unit` or `tune_unit` after successful execution.
- **Resource Management**: Monitor remaining work units (starting with 24) to avoid exceeding limits during processing.
- **Submission Tool**: Use `deliver` explicitly for product delivery, as specified in the task instruction.

Current observations and environment feedback always override this skill.