---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Steps
- Always check starting stock for pre-existing outputs
- Use `deliver` when product meets target requirements
- Avoid redundant processing when outputs are already available

### Required Processing Order
1. Start with `calibrate_bench` → `form_core` → `treat_core` (use starting stock if available)
2. Sequence: `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit`
3. Finalize with `finish_work_order` when all acceptance criteria are met

### Validation Checks
- Verify all acceptance rules are met before submission
- Confirm required outputs are present in available_outputs
- Use `inspect` to confirm processing chain completion
- Ensure outputs are reused where possible (e.g., treated_core → formed_core)

### Dependency Handling
- Always verify prerequisite outputs before processing
- Reuse completed outputs when possible
- Avoid repeating completed operations
- Check starting stock for pre-processed outputs (e.g., treated_core) to avoid redundant steps
- Execute operations in the order: form_core → activate_joint → shape_joint → assemble_unit
- DO NOT skip calibration steps. Always verify outputs match acceptance rules before submission

## Key Workflow Steps
1. Verify prerequisites: Before calling any processing tool, confirm all required inputs are present in available_outputs.
2. Leverage completed operations: After each step, check available_outputs to see if previous operations can fulfill future dependencies.
3. Avoid redundant steps: Skip tools whose prerequisites are not yet met.
4. Check acceptance rules: Ensure all outputs in acceptance rules are produced before submission.
