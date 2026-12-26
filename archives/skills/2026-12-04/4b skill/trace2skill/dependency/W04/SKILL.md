# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. **Pre-check dependencies**: Verify all required inputs are available in `available_outputs` before calling any tool.
2. **Track dependencies**: Maintain clear understanding of prerequisite-output relationships between steps.
3. **Validate before submission**: Always inspect `available_outputs` before using `finish_work_order` or `deliver` to ensure all required outputs are completed.
4. **Follow logical order**: Execute steps in an order that respects dependencies (e.g., form_core → treat_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit).
5. **Use inspection**: Verify available_outputs and remaining resources after each step. Confirm all required inputs are present before executing any processing tool.
6. **Check starting_stock**: Reuse pre-existing outputs that meet the target's acceptance rules.
7. **Avoid premature submission**: Do not submit until all required outputs are confirmed through `inspect` and the target's acceptance rules are fully satisfied.
8. **Do not repeat operations**: Scrapping a workpiece for redundant processing is not allowed.
9. **Use correct submission tools**: Use `finish_work_order` for local orders and `deliver` for product orders when target outputs are met.

[See [references/dependency-checks.md](references/dependency-checks.md) for detailed dependency validation steps]
[See [references/tool-order-verification.md](references/tool-order-verification.md) for detailed sequences]


## File references/dependency-checks.md

# Dependency Check Guide
1. Check `available_outputs` for all required inputs before tool calls.
2. Review tool descriptions and acceptance rules for input/output requirements.
3. Order operations based on dependencies using `available_outputs` and tool descriptions.
4. Verify all outputs in acceptance rules are present before proceeding.
5. Use `episode_completed_operations` to infer earlier processing from `starting_stock`.
6. Skip tools with missing prerequisites and inspect `available_outputs` to identify missing components.

## File references/tool-order-verification.md

## Tool Execution Sequence
1. form_core
2. treat_core
3. activate_joint
4. shape_joint
5. assemble_unit
6. calibrate_bench
7. tune_unit
8. package_unit

## Verification
After each step, check `available_outputs` for required outputs (assemble_unit, treat_core) before packaging.

