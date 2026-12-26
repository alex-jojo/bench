# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Requirements
1. **Verify prerequisites**: Use `inspect` before critical operations like `activate_joint`/`form_core` to confirm required inputs (e.g., `shape_joint`) are available.
2. **Prioritize relevance**: Execute only tools directly contributing to the target output. Avoid unrelated steps like `tune_unit`/`treat_core`.
3. **Adhere to sequence**: Complete prerequisite steps (`calibrate_bench` → `form_core` → `shape_joint` → `activate_joint` → `assemble_unit` → `tune_unit`) in the correct order.
4. **Check dependencies first**: Validate all required outputs exist before executing tools like `activate_joint`.
5. **Inspect regularly**: Use `inspect` after each step to track progress and validate completed operations.

### Key Strategies
- **Direct Dependency Targeting**: Prioritize tools producing required outputs (e.g., `calibrate_bench` for `output:calibrate_bench`) to minimize steps.
- **Starting Stock Leverage**: Inspect starting_stock first to avoid redundant processing; use available outputs like `treated_core`/`formed_core` directly when possible.
- **Correct Submission Tools**: Use `finish_work_order` for local targets, `deliver` for delivery orders, and `submit` for product orders.

### Analyze Tools for Direct Outputs
Identify tools that directly produce required outputs to minimize steps. Check tool 'produces' fields against target requirements.

### Verify Initial State
Always inspect starting_stock first. Confirm available resources and prerequisites before processing.

### Check Starting Stock
Verify pre-existing resources in starting_stock to avoid redundant processing steps.

### Validate Dependency Chain
Confirm all prerequisites (e.g., treated core → formed core) are completed before proceeding. Cross-check target's acceptance rule with available_outputs; hidden requirements like multiple outputs (e.g., treat_core, form_core, activate_joint) must be fulfilled before submission.

### Optimal Processing Order
Prioritize resource-intensive steps first (e.g., treat_core, form_core) to maintain work units. Sequence operations to ensure prerequisites are available for dependent steps.

### Monitor Resources
Use `inspect` after major operations to track work units and avoid shortages. Verify critical outputs after each processing step to confirm output availability and correct sequencing.

### Final Submission Checklist
Confirm all required outputs (treated core, formed core, activated joint, shaped joint, assembled unit) are present in `available_outputs`. Use `inspect` to validate completion before invoking `deliver`/`finish_work_order`. Select submission tool matching the work order's target type (finish_work_order for products, deliver for deliveries). Submit immediately after final output is available to minimize calls.


## Critical workflow checklist

- [ ] Confirm all starting stock outputs are accounted for
- [ ] Generate all acceptance rule outputs before submission
- [ ] Process tools in dependency order to enable output reuse
- [ ] Use `inspect` after major processing steps (e.g., calibration, core treatment, joint activation) to validate progress

### Reference
See [workflow-patterns.md](references/workflow-patterns.md) for optimal processing sequences and validation tips

## File references/workflow-patterns.md

## Optimal Processing Sequences
### Core-first approach
1. `calibrate_bench` → 2. `form_core` → 3. `treat_core`
4. `shape_joint` → 5. `activate_joint`
6. `assemble_unit` (using shaped joint and treated core) → 7. `package_unit`

### Validation tip: Always inspect after steps 3, 5, and 7 to confirm output availability before proceeding.

