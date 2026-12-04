# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Key Practices

- **Initial Inspection**: Always begin by inspecting the workpiece to identify available resources and required outputs. Confirm prerequisites (e.g., "output:activate_joint") are met before executing operations.
- **Targeted Processing**: Directly execute tools that produce the specific output required by the target (e.g., "shape_joint" when "output:shape_joint" is needed). Skip non-essential steps (e.g., reprocessing "treat_core" if not required).
- **Output Validation**: Use the inspect tool to confirm required outputs are present in available_outputs before submission. Verify alignment with target acceptance rules after critical steps (e.g., `form_core`).
- **Submission Strategy**: Use `finish_work_order` for local targets (named output) or `deliver` for product-level acceptance. Submit immediately once all required outputs are available.
- **Efficiency Guidelines**: For single-output targets with no prerequisites, process directly without intermediate steps. Prioritize direct execution followed by submission.


## Common Pitfalls to Avoid

- ❌ Do not assume processing order validity; validate against target acceptance rules
- ❌ Do not skip `inspect` calls; they are zero-cost and critical for state awareness
- ❌ Do not submit until all required outputs (e.g., `assemble_unit`, `package_unit`) are confirmed in available_outputs
- ❌ Avoid redundant steps like repeated inspections or unrelated processing
- ❌ Never repeat completed operations, as this permanently scraps the workpiece


## Processing Sequence
Follow this order: `treat_core` → `form_core` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`. For joint-related steps, execute `activate_joint` → `shape_joint` before calibrating the bench. Verify each step's output before proceeding.


## Submit Immediately After Final Output
After generating the last required output (e.g., `package_unit`), use the `deliver` tool without delay. Verify all acceptance rules are satisfied before submission. Only call `deliver` when all required outputs (e.g., `treated_core`, `formed_core`, `calibrated_bench`, `assembly_unit`, `tuning_unit`, `packaging_unit`) are confirmed in available_outputs.


## References
- [Dependency Verification Workflow](references/dependency-verification.md): Detailed steps for confirming prerequisites using the inspect tool.


## File references/dependency-verification.md

---
name: dependency-verification
description: Detailed guidance on verifying processing dependencies using the inspect tool.
---

# Dependency Verification Workflow

## When to Use This Guide
Follow this reference when you need to confirm prerequisites for critical operations like `assemble_unit`.

## Step-by-Step Process
1. **Trigger Inspection**: Call `inspect` to read `available_outputs` and `episode_completed_operations`.
2. **Cross-Reference Requirements**: Check the target's acceptance rules to identify required inputs (e.g., `form_core`, `tune_unit`).
3. **Validate Completeness**: Ensure all required outputs are present in `available_outputs`.
4. **Proceed Conditionally**: Only execute the next processing step if prerequisites are met.

## Example
For `assemble_unit`, confirm `form_core` and `tune_unit` are in `available_outputs` before proceeding.

