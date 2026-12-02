# Produce and Deliver Qualified Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the product delivery task by utilizing pre-existing assembly outputs, executing required packaging and tuning operations, and submitting the final product for delivery.

## Possible Strategies
1. **Inspect Current State**: Verify available outputs and resources to confirm prerequisites for subsequent steps.
2. **Execute Packaging**: Use the packaging station to produce the packaging-station output.
3. **Apply Tuning**: Run the tuning station to produce the tuning-station output.
4. **Submit for Delivery**: Use the `deliver` tool to finalize the product delivery.

## Retrieved Lessons
- **Leverage Existing Outputs**: The `assemble_unit` output (assembly-station) is already available, reducing the need for redundant processing.
- **Sequence Packaging and Tuning**: These steps are critical for final product qualification and must be executed in order.
- **Inspection as Verification Step**: Confirm all prerequisites are met before proceeding to avoid irreversible failures.

## Execution Checklist
1. **Inspect**: Confirm available outputs (`treat_core`, `form_core`, `activate_joint`, `assemble_unit`, `shape_joint`) and remaining resources (work units: 24, calls: 32).
2. **Package Unit**: Run `package_unit` to produce `output:package_unit` (costs 1 work unit).
3. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit` (costs 1 work unit).
4. **Deliver**: Submit the final product via `deliver` when all required outputs (`package_unit`, `tune_unit`, and existing assembly outputs) are confirmed.

## Cautions
- **Resource Management**: Ensure sufficient work units (at least 2 remaining after packaging and tuning) to avoid processing failures.
- **Order Dependency**: `package_unit` and `tune_unit` must be executed after assembly to meet delivery acceptance rules.
- **Submission Validity**: Only use `deliver` when all outputs in the acceptance rule are present; avoid using `finish_work_order` unless explicitly required by the task.
- **Avoid Redundancy**: Skip steps already completed (e.g., `assemble_unit` is pre-supplied) to minimize calls and work units.