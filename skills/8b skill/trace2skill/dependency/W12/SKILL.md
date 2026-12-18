# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Checks
1. **Verify prerequisites**: Check `available_outputs` and `starting_stock` before each tool call. Confirm `treat_core` completion before `form_core`, and ensure all inputs for `calibrate_bench`/`tune_unit` are present.
2. **Follow sequence rules**: Execute tools in this order: `form_core` → `treat_core` → `assemble_unit` → `tune_unit` → `package_unit`. Validate dependencies explicitly (e.g., `shape_joint` requires `activate_joint`, `calibrate_bench` requires `shape_joint`).
3. **Avoid redundancy**: Perform only operations required by the target output's acceptance rules. Skip non-essential steps like `calibrate_bench`/`tune_unit` unless explicitly needed.
4. **Resource management**: Prioritize essential steps first to preserve work units for critical operations.
5. **Inspect checkpoints**: Use `inspect()` after each critical step to track `available_outputs` and ensure all dependencies are met before proceeding.

### Do Not Skip Steps
Skipping essential operations like `form_core` creates irreparable gaps. Always complete all required processing steps before attempting assembly or delivery.


## Learning objective

## Critical workflow pattern
1. Always inspect available_outputs first
2. Apply learned dependencies from starting_stock
3. Execute only required processing steps
4. Monitor work units throughout
5. Submit only when all prerequisites are met

## Key Workflow Strategies
- **Target-first approach**: Identify required outputs directly from acceptance rules before processing
- **Critical inspection**: Use `inspect` after core-treatment, assembly, and packaging to verify progress
- **Tool specificity**: Use `finish_work_order` for local targets, `deliver` for product orders, and always match submission tools to order types

- [Dependency verification checklist](references/workflow-patterns.md)

## File references/workflow-patterns.md

## Dependency Verification Checklist
- Cross-reference starting_stock with target requirements
- Confirm all inputs for each tool are completed
- Track work unit consumption
- Avoid redundant operations
- Inspect outputs before final steps

Example: Package_unit requires tune_unit output, which must be completed before execution.

