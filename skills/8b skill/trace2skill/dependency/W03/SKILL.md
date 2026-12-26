# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Infer processing dependencies from instance experience, produce required outputs directly when possible, confirm availability via inspection, and use finish_work_order for submissions requiring acceptance validation. Always inspect starting_stock and available_outputs first; skip processing if required outputs exist. Verify execution order: shape_joint before assemble_unit, treat_core before package_unit. Monitor work units for resource-sensitive steps. Use finish_work_order for local targets, deliver for product orders, and ensure all acceptance rule outputs are present before submission.


## New Section

## Critical Workflow Guidance
### Pre-Processing Validation
1. **Verify tool prerequisites**: Cross-reference `available_outputs` and `starting_stock` before executing any operation. For example, `package_unit` requires `tune_unit` output.
2. **Check acceptance rules**: Confirm target deliverables' requirements from recorded experience before starting processing.

### Dependency Prioritization
- Follow implied processing chains (e.g., shape_joint → assemble_unit → package_unit)
- Use `inspect` after each step to track progress toward target requirements

### Submission Safeguards
- **Product orders**: Ensure packaging-station output is complete before using `deliver`
- **Local orders**: Confirm all outputs in acceptance rule are fulfilled before `finish_work_order`
- **Never submit** until `inspect` verifies all required outputs are present

**Warning**: Premature submission (e.g., after treat_core, form_core) will fail due to missing components like assemble_unit and shape_joint.

## New Section

## Dependency Validation Workflow
1. Inspect starting_stock and target requirements
2. Apply dependencies in execution order: shape_joint → assemble_unit, treat_core → form_core → package_unit
3. Confirm outputs match acceptance rules before submission

See [dependency-patterns.md](references/dependency-patterns.md) for detailed patterns and failure prevention guidance.

## File references/dependency-patterns.md

## Dependency Patterns

### Pre-existing outputs
Check starting_stock for available outputs like activate_joint. Skip processing if present.

### Required sequence
Always shape_joint before assemble_unit. Treat_core must precede form_core, which must precede package_unit.

### Submission rule
Use finish_work_order when all acceptance outputs are present in available_outputs.

