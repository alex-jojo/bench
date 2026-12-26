# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

When the target is a single output that can be directly produced by a tool, use that tool immediately. Always inspect available_outputs before submission to verify requirements. Use finish_work_order for product delivery and assemble_unit for local orders as specified in acceptance rules.

Follow the sequence: calibrate_bench → form_core → treat_core → shape_joint → assemble_unit → tune_unit → package_unit. Reuse starting stock outputs first. Inspect after each processing step to verify availability of required outputs.

Check acceptance rules for product qualification: require output:package_unit and output:assemble_unit.

Validate all prerequisites are met before proceeding. Use inspect() after each tool invocation to check available_outputs and remaining work units.

Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order. Always use `inspect` to verify available_outputs and episode_completed_operations before executing any processing tool. Cross-check required inputs for each tool against `available_outputs` to ensure all prerequisites are met.

Prioritize calibrate_bench first, then form_core and treat_core before shape_joint. For shape_joint, ensure output:activate_joint is available. Validate operation order aligns with dependency rules from work-order history.

Before final steps, confirm all required inputs (e.g., assemble_unit, package_unit) are present in `available_outputs`. Do not repeat processing steps without explicit prerequisite validation.

Use `inspect` to validate acceptance rules before calling finish_work_order or deliver. Always check target's acceptance rules to avoid unnecessary operations.

Refer to [workflow-patterns.md](references/workflow-patterns.md) for detailed step-by-step examples of sequential processing and starting stock usage.


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed examples of sequential processing and starting stock usage

## Sequential Processing
1. Always process form_core first, then treat_core.
2. Assemble_unit requires form_core and treat_core.
3. Package_unit must follow assembly.

## Starting Stock
- Use form_core and treat_core from starting stock.
- Skip redundant processing steps if inputs are available.

## Submission
- Submit only after all acceptance rules are met.
- No extra steps beyond required processing.

