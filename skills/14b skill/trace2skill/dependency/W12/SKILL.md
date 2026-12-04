---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer component dependency chains and optimize processing sequences based on recorded work-order histories. Follow these proven strategies:
1. Prioritize reusing pre-existing outputs from starting_stock to avoid redundant processing
2. Execute core-forming (form_core) and treatment (treat_core) before assembly, tuning, and calibration
3. Verify output completeness via inspection before submission
4. Use deliver only when all product requirements are fulfilled

## Processing Sequence Guidelines
1. Execute core-forming (form_core) and treatment (treat_core) before assembly
2. Complete unit tuning (tune_unit) prior to assembly
3. Final assembly (assemble_unit) must precede submission
4. Verify all product-orion acceptance rule components are complete via inspect before finish_work_order


## Prerequisite Validation

Before executing any operation:
1. Use the inspect tool to read available_outputs and episode_completed_operations
2. Confirm all required prerequisites are completed
3. Check starting_stock to avoid reprocessing existing outputs
4. Only proceed if the operation's inputs are fully satisfied

## Avoid Redundant Processing
When processing:
- Inspect first to confirm outputs are not already present in starting_stock
- Skip operations that would recreate existing outputs
- Use the inspect tool after each step to validate progress
- Never assume an output is missing if it appears in starting_stock

## Verification Protocol

## Verification Checklist
- [ ] Use `inspect` to confirm available_outputs matches delivery acceptance rules
- [ ] Validate all prerequisite outputs are completed before packaging/tuning
- [ ] Skip processing steps with outputs already present in starting_stock
- [ ] Confirm no work units remain before final submission

## Critical Workflow Steps
1. Start by inspecting available outputs and remaining resources.
2. Identify the minimal sequence of operations required to produce the target output based on tool descriptions and starting stock.
3. Execute only those operations in the correct order, verifying prerequisites at each step with `inspect`.
4. Submit via `finish_work_order` or `deliver` only when all acceptance rules are satisfied.
5. Always use the `inspect` tool before executing final processing steps (e.g., `tune_unit`, `deliver`) to verify available_outputs and remaining resources.
6. Focus only on operations necessary to fulfill the target
7. Avoid adding intermediate steps that do not contribute to the final goal

## Example Workflow Pattern

## Example Workflow Pattern
For a calibration target:
1. Verify starting_stock contains required inputs
2. Execute `activate_joint` → `shape_joint` → `calibrate_bench` in sequence
3. Submit via `finish_work_order` immediately after producing the final output

## Resource Efficiency Checklist
- Avoid exploratory operations not explicitly required by acceptance rules
- Reuse completed outputs across processing steps
- Confirm via inspect that all prerequisites are met before proceeding
- Submit only after all required outputs (e.g., assemble_unit) are available