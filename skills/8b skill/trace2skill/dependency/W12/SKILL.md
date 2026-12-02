---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Key Strategies
- **Infer Hidden Dependencies**: Analyze acceptance rules and task context to identify implicit prerequisites.
- **Optimize Submission Tools**: Match `finish_work_order`/`deliver` to target type. Confirm all acceptance rule outputs are available.
- **Minimize Calls**: Submit immediately after final processing to reduce calls.

### Workflow Patterns
1. **Dependency Validation**: Cross-check starting_stock and `available_outputs` before processing. Skip redundant steps for pre-existing outputs.
2. **Processing Order**: Execute core formation (`form_core` → `treat_core`) before joint shaping or assembly.
3. **Output Verification**: Confirm all required outputs are in `available_outputs` before submission. Final submission requires all six outputs.


## New Section

## Critical Workflow Principles
- **Dependency First**: Always validate prerequisites via `inspect` before executing tools (e.g., `form_core` → `treat_core` → `activate_joint`).
- **Target Alignment**: Use `finish_work_order` for local orders, `deliver` for product/delivery targets. Confirm acceptance rules match available_outputs.
- **Direct Processing**: Prioritize tools that directly produce required outputs (e.g., `activate_joint` → shaped joint). Avoid unnecessary steps.
- **Resource Efficiency**: Leverage starting_stock outputs to prevent redundant processing. Track work units to avoid failed operations.
- **Sequential Validation**: After each operation, use `inspect` to confirm success before proceeding.

## Core Preparation Sequence
1. `form_core` → `treat_core` → `activate_joint` (foundation for joints)
2. `shape_joint` requires `activate_joint`
3. `assemble_unit` depends on core and joint readiness
4. `package_unit` must complete before delivery

## Critical Checks
- **Preprocessing**: Verify all required outputs (e.g., `package_unit`) exist in `available_outputs` before submission.
- **Redundancy Avoidance**: Do not reprocess outputs in starting_stock or already in `available_outputs`.
- **Final Validation**: Ensure all six outputs (`form_core`, `assemble_unit`, `shape_joint`, `calibrate_bench`, `tune_unit`, `package_unit`) are present for product orders.