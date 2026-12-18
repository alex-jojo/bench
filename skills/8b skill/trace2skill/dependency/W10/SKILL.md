---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Steps
1. **Check starting_stock first** - Reuse pre-existing outputs (treated_core, formed_core, assembly-station output) to avoid redundant processing.
2. **Process in dependency order**: form_core → shape_joint → activate_joint → calibrate_bench → tune_unit → package_unit.
3. **Use correct submission tool**: `deliver` for product orders, `finish_work_order` for local orders.
4. **Validate acceptance rules**: Inspect available_outputs and episode_completed_operations before submission. Confirm all required outputs (activated joint, shaped joint, calibrated fixture, tuned unit, packaged unit) are complete.

## Dependency Validation Checklist
1. Read `starting_stock` and target requirements
2. For each operation, cross-check `inspect` outputs against tool prerequisites
3. Never assume dependencies are satisfied without explicit verification
4. Use `inspect` before `calibrate_bench`, `assemble_unit`, and other critical steps

## Mandatory Checklist
- Always call `inspect` before processing or submission
- Validate inputs against tool requirements
- Use `deliver` for product orders requiring packaging; use `finish_work_order` for local orders
- Confirm packaging-station output exists for delivery acceptance

### Avoidable pitfalls
- Do not initiate processing without confirming all prerequisites
- Do not submit incomplete workpieces
- Do not repeat operations on completed outputs
- Do not skip inspections after critical processing steps
- Do not use incorrect submission tools (e.g., `deliver` for local orders)
- Do NOT: Skip dependency checks or submit incomplete workpieces. Always verify available_outputs match acceptance rules.


## New Section

## Key Workflow Steps
- **Verify prerequisites**: Use `inspect` to confirm all inputs are present in starting_stock
- **Direct processing**: Select the tool that produces the exact required output (e.g., `shape_joint` for joint-shaped outputs)
- **Output validation**: Perform inspections after critical steps (core-forming, joint-activation, calibration) to confirm output availability
- **Submission selection**: Use `finish_work_order` for product targets, `deliver` for local orders
- **Immediate submission**: Call `deliver` or `finish_work_order` as soon as the target output is available