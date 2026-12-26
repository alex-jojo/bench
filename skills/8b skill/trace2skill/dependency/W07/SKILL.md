# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Requirements
1. **Always inspect available_outputs before executing tools** using the `inspect` command
2. **Verify all dependencies** for each tool are present in available_outputs
3. **Prioritize calibration steps** (calibrate_bench) before core-forming (form_core)
4. **Check tool descriptions** for hidden input requirements
5. **Use inspection to track** completed operations and output availability

### Prerequisite Checks
Before using any processing tool, inspect available_outputs to confirm all required inputs are present. Verify prerequisites against starting_stock and completed outputs. Prioritize steps directly contributing to the target deliverable. Avoid non-essential operations like tune_unit or calibrate_bench unless explicitly required by the target's acceptance rule.

### Dependency Sequence
Follow sequential dependencies: treat_core → form_core → activate_joint → shape_joint → assemble_unit → tune_unit → calibrate_bench → package_unit. Confirm 5 work units are allocated for this sequence. Always inspect available_outputs before processing; if any step's output is missing, scrap the workpiece and restart with starting_stock.

### Submission Validation
1. Confirm submission tool matches target type: use `deliver` for product delivery orders and `finish_work_order` for local orders
2. Systematically audit all outputs in the acceptance rule before submission
3. Cross-check completed operations against target requirements
4. Monitor remaining work units and call limits to prevent resource exhaustion

Failure penalty: Repeating completed operations or using invalid inputs scraps the workpiece. Use this checklist before each tool call:
- Does the tool's input match available_outputs?
- Are all required dependencies completed?
- Does this operation follow the correct processing sequence?

Preparation steps:
- Explicitly verify tool dependencies from descriptions or context
- Confirm all outputs are available before submission
- Track failed operations and backtrack to resolve prerequisites immediately

See [references/workflow-patterns.md](references/workflow-patterns.md) for validated processing chains and resource patterns.


## New Section

## Processing sequence checklist
1. Check starting_stock for pre-processed components (treated_core, activated_joint)
2. Execute operations in dependency order with 1 work unit per step
3. Validate outputs match target requirements before submission
4. Use inspect tool to confirm all required outputs are present

## File references/workflow-patterns.md

## Common Processing Chains
- Core pathway: treat_core → form_core → assemble_unit → tune_unit
- Calibration pathway: calibrate_bench → package_unit → deliver

## Resource Tracking
Always verify work units: 1 per processing step, 0 for submission. Never proceed if units < 0.

