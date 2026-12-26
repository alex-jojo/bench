# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always use `inspect` to verify prerequisites: check `available_outputs` and `episode_completed_operations` before executing tools. Critical dependencies like `calibrate_bench` must precede tools requiring calibrated fixtures (e.g., `form_core`). Follow sequential processing rules (calibration → treatment → assembly → tuning → packaging) to avoid permanent workpiece scrap. Prioritize operations directly required by the target's acceptance rule; skip unrelated steps like `treat_core` when not needed. Confirm all outputs in acceptance rules are complete via inspection before submission.


## New Section

## Key Workflow Steps
1. Inspect starting_stock and target requirements
2. Process dependencies in order (prerequisites first)
3. Validate outputs match acceptance rules
4. Submit only when all required outputs are complete

## Leverage Initial Stock
Check starting_stock contents before any processing. Use available outputs as inputs to avoid redundant tool calls.

## Dependency Ordering
Sequence tools based on input requirements: activate_joint → shape_joint → calibrate_bench → tune_unit → package_unit.

- [dependency-checklist](references/dependency-checklist.md)

- [workflow-patterns](references/workflow-patterns.md)

## File references/dependency-checklist.md

### Dependency Verification Checklist
- [ ] Confirm starting_stock contains all required inputs
- [ ] Use `inspect` to validate available_outputs before processing
- [ ] Cross-reference tool acceptance rules for prerequisites
- [ ] Track completed operations to avoid redundant steps
- [ ] Prioritize target-relevant operations only

### Common Order Errors
- Never process form_core if treat_core is in starting_stock
- Always tune_unit before package_unit
- Assemble_unit must precede shape_joint

## File references/workflow-patterns.md

## Mandatory Packaging Step
Always execute `package_unit` after tuning_unit to produce packaging-station output. This is a required component for delivery acceptance.

## Sequential Dependency Enforcement
Process in this order: form_core → treat_core → assemble_unit → tune_unit → package_unit. Skipping steps creates incomplete products.

