# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock contains required inputs (formed core, treated core, assembly-station output). Follow sequence: treat_core → form_core → calibrate_bench → assemble_unit → tune_unit → package_unit. Use finish_work_order for local orders with single outputs; use deliver for product orders requiring full acceptance rule outputs. Always inspect available_outputs after each step and confirm all acceptance rule outputs are present before submission.


## New Section

## Validation Checkpoints
1. Confirm starting_stock matches target inputs
2. Ensure all target tools are accessible
3. Apply dependencies in exact order required by acceptance rules
4. Verify outputs via inspect before final processing

## New Section

## Submission Guidance
- Use finish_work_order for local orders with single outputs
- Use deliver for product orders requiring full acceptance rule outputs
- Always inspect workpiece before submission to confirm all required outputs are present

See [references/workflow-patterns.md](references/workflow-patterns.md) for detailed patterns and common pitfalls

## File references/workflow-patterns.md

## Core Workflow Patterns
### Standard Sequence
`treat_core → form_core → calibrate_bench → assemble_unit → tune_unit → package_unit`

### Validation Checks
- Always verify starting_stock contains required inputs
- Confirm outputs match acceptance rules before delivery

### Common Pitfalls
- Skipping calibration step causes assembly failures
- Missing package_unit results in incomplete delivery

