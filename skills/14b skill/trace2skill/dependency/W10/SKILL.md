# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference Materials
- [Workflow Patterns](references/workflow-patterns.md): Detailed examples of sequential processing, dependency resolution, and common failure patterns


## Efficiency Optimization
- Execute minimal path: inspect → required processing → submit
- Avoid redundant inspections after initial verification
- Prioritize direct processing over multi-step sequences when prerequisites are met


## Submission Protocols
- Use `finish_work_order` when target outputs are confirmed in `available_outputs`
- Reserve `deliver` for delivery orders requiring full product acceptance
- Never repeat completed operations to prevent workpiece scrapping


## Validation Checkpoints
- Always call `inspect` before processing to confirm available outputs.
- Never repeat a completed operation (prevents scrapping the workpiece).
- Use `deliver` only after all required outputs are explicitly listed in `available_outputs`.
- Cross-reference `episode_completed_operations` with target acceptance rules.


## Starting Stock Verification
Always inspect the workpiece to identify pre-existing outputs (e.g., `output:form_core`, `output:activate_joint`, `output:treat_core`) before initiating processing. Adjust your workflow based on available starting_stock to avoid redundant operations.


## Key Workflow Principles
1. **Inspect starting_stock first** to identify pre-existing outputs (e.g., `output:treat_core`, `output:activate_joint`) using the `inspect` tool.
2. **Verify alignment with target requirements** (e.g., check if `output:form_core` is needed for `assemble_unit`).
3. **Direct processing when prerequisites are absent**:
   - Use `treat_core` directly on unprocessed stock (R01)
   - Use `activate_joint` when available_outputs is empty
4. **Reuse existing outputs** to avoid redundant processing (e.g., skip `treat_core` if output is already present).
5. **Follow validated sequences**:
   - `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver` for delivery orders
   - `shape_joint` → `output:shape_joint` for single-step fulfillment
6. **Submit via `finish_work_order`** for local targets; use `deliver` only for delivery orders.
7. **Optimize efficiency**: inspect → required processing → submit, avoiding redundant inspections.


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed examples of sequential processing, dependency resolution, and common failure patterns
---

# Workflow Patterns Reference

## Core Processing Sequence for Delivery
**Required Order**:
1. `form_core` → produces `output:form_core` (required for `shape_joint`)
2. `shape_joint` → produces `output:shape_joint` (required for `assemble_unit`)
3. `assemble_unit` → produces `output:assemble_unit` (required for `calibrate_bench`)
4. `calibrate_bench` → produces `output:calibrate_bench` (required for `tune_unit`)
5. `tune_unit` → produces `output:tune_unit` (required for `package_unit`)
6. `package_unit` → produces `output:package_unit` (required for `deliver`)

## Dependency Validation Example
If starting_stock contains `output:activate_joint` and `output:treat_core`, but lacks `output:form_core`, execute:
```plaintext
form_core (step 1)
inspect (validate output:form_core)
shape_joint (step 2)
... and so on
```

## Common Failure Patterns
- Repeating operations (e.g., calling `form_core` twice) permanently scrapps the workpiece.
- Delivering before `output:package_unit` is available results in rejection.
- Skipping `calibrate_bench` before `assemble_unit` causes dependency failures.
- Using `deliver` without `output:package_unit` triggers rejection.

## Acceptance Rule Validation
- Delivery requires all outputs from steps 1-6 above
- Always verify via `inspect` after completing each critical path stage
- Never skip packaging before delivery attempt

