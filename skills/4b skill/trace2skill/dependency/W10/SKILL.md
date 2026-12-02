# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. **Prerequisite Check**: Always inspect available_outputs before executing any tool. Verify all required inputs exist in `available_outputs` and `episode_completed_operations`.
2. **Tool Sequence**: Follow form_core → treat_core → shape_joint → calibrate_bench → assemble_unit → package_unit. Calibration requires treated_core and formed_core; assemble_unit requires package_unit.
3. **Inspection Depth**: Run `inspect` after each processing step to confirm available_outputs and remaining resources. Validate outputs against acceptance rules before proceeding.
4. **Starting Stock**: Check `starting_stock` first. Reuse pre-existing outputs where possible.
5. **Work Unit Tracking**: Track work units strictly to avoid overuse. Prioritize operations with dependencies.
6. **Acceptance Rules**: Verify all outputs in acceptance rules are available before submission. Use `inspect` to confirm alignment with criteria.

- [prerequisite-checks](references/prerequisite-checks.md)


## File references/prerequisite-checks.md

## Prerequisite Check Patterns

### Before form_core
1. Inspect available_outputs for activated_joint and shaped_joint
2. Check episode_completed_operations for calibrate_bench and treat_core
3. Confirm all required inputs are present before executing form_core

### Before assemble_unit
1. Verify package_unit is completed
2. Ensure all component outputs are available
3. Use inspect to validate alignment with acceptance rules

### Critical Operation Pattern
- Always inspect after each processing step
- Delay critical operations until all dependencies are confirmed
- Use inspect to infer missing prerequisites

