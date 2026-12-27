---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Validation Requirements
- Verify all required inputs are present in available_outputs before executing any tool. Missing dependencies cause irreversible failure.
- Follow dependency chains strictly: assemble_unit must complete before tune_unit. Out-of-order execution leads to processing errors.
- Always call `inspect` after shape_joint, assemble_unit, and package_unit to confirm outputs match acceptance rules.
- Check starting_stock contains activate_joint, treat_core, and form_core.
- Use `deliver` for final submission only when all required outputs (treat_core, form_core, shape_joint, calibrate_bench, assemble_unit, tune_unit, package_unit) are present.


### Inspection Protocol
Use `inspect` to verify available_outputs and starting_stock before processing. Confirm all prerequisites are explicitly satisfied. Always inspect after critical tools (e.g., calibrate_bench) and before submission.


### Processing Workflow
1. Start with starting_stock
2. Complete all required operations in sequence (treat_core → form_core → shape_joint → activate_joint → assemble_unit → package_unit)
3. Use `inspect` to validate all outputs match acceptance rules
4. Only submit via `deliver` when all target outputs are present.


## Required Workflow Sequence

Follow this exact order: form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver. All outputs must be produced before submission.