# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify prerequisites using `inspect` before tool execution. Check available_outputs and episode_completed_operations to ensure all required inputs are present. Follow sequential dependencies inferred from tool descriptions and inspection reports. Focus exclusively on processing steps required by the target's acceptance rule. Avoid redundant operations that do not contribute to the final deliverable. Missing prerequisites for critical tools like `calibrate_bench` will cause irreversible failures.


## New Section

## Key Workflow Steps
1. Start by inspecting starting_stock and target requirements
2. For each processing step, verify all prerequisites are met using `inspect`
3. Only execute steps that contribute to the final deliverable
4. Use `inspect` after each operation to track progress
5. Prioritize direct use of starting_stock inputs over redundant processing steps that consume work units

See [Dependency Verification Checklist](references/dependency-check-checklist.md) for detailed validation criteria. See [Workflow Patterns](references/workflow-patterns.md) for dependency resolution sequences.
## Critical Workflow Checks
1. **Verify prerequisites**: Before invoking any processing tool, use `inspect` to confirm all required inputs are present in `available_outputs`.
2. **Avoid redundancy**: Execute only processing steps explicitly required by the target output's acceptance rules.
3. **Monitor resources**: Track remaining work units and available outputs to prevent resource exhaustion.
4. **Validate sequence**: Ensure operations follow dependency chains (e.g., form_core → treat_core → shape_joint → activate_joint → assemble_unit → tune_unit → package_unit) before final submission.

## Submission Safeguards
- **Never submit incomplete work**: Final submission requires all outputs in the target's acceptance rule. Use `inspect` to validate completeness before invoking `deliver` or `finish_work_order`.
- **Match submission tool to target type**: Use `deliver` for product/delivery targets, `finish_work_order` for local orders.

## Validation Checkpoints
- Always inspect available_outputs before submission
- Verify all required outputs in the target's acceptance rule are present
- Confirm packaging steps (e.g., `package_unit`) are completed for product orders
- Cross-check processing order against acceptance rules
- Never assume steps are redundant if listed in required_outputs
- Explicitly include all mandated processing tools (e.g., `package_unit`) before delivery

## Key Strategies
- **Direct Tool Application**: Use tools that explicitly produce required outputs (e.g., treat_core for treated_core) to minimize calls
- **Inspection Protocol**: Inspect starting_stock/available_outputs before processing; verify completion before submission
- **Submission Matching**: Use `finish_work_order` for local outputs, `deliver` for product delivery

### Workflow Principles
1. **Prerequisite Verification**: Confirm all inputs are available via inspection before processing
2. **Dependency Order**: Process in sequence (treat_core → form_core → shape_joint → assemble_unit) to ensure input availability
3. **Immediate Submission**: Submit as soon as target outputs are achieved to minimize calls

### Critical Warnings
- Do not reprocess outputs already in starting_stock
- Verify prerequisite outputs are completed before dependent operations
- Delay submission only when additional processing is required


## File references/dependency-check-checklist.md

## Dependency Verification Checklist
- [ ] Confirm all required inputs are in available_outputs
- [ ] Check if output is needed by downstream steps
- [ ] Validate against target deliverable's acceptance rules
- [ ] Use `inspect` to verify prerequisites before processing
- [ ] Avoid steps that produce outputs not required by the target
- [ ] Read the target's acceptance rule and starting stock
- [ ] Infer required outputs for each tool using task rules
- [ ] Confirm all prerequisites are met before execution
- [ ] Track completed operations to avoid duplication
- [ ] Use inspect to validate available_outputs before critical steps

## File references/workflow-patterns.md

## Dependency Resolution Patterns
1. **Prerequisite Validation**: Always call `inspect` first to understand available_outputs and required inputs
2. **Ordered Execution**: Process in this sequence: form_core → treat_core → shape_joint → activate_joint → assemble_unit → tune_unit → package_unit
3. **Submission Safeguards**: Only use `deliver` when all outputs in the target's acceptance rule are present

