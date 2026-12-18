---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Before executing any processing tool:
1. Verify all required inputs are available via `inspect`
2. Prioritize operations directly contributing to the target deliverable
3. Follow sequential dependency chains from starting_stock to final output
4. Avoid unrelated tools like `calibrate_bench` or `tune_unit` unless explicitly required by the target's acceptance rules

Use `inspect` after each operation to confirm:
- All required outputs for next steps are available
- No missing prerequisites exist
- Resource constraints won't block critical operations

## Key Strategies

- **Prioritize Target-Specific Operations**: Execute tools directly required by the target (e.g., `calibrate_bench`) immediately after completing prerequisites.
- **Leverage Starting Stock**: Use pre-existing materials (treated core, formed core, activated joint) to avoid redundant processing.
- **Prerequisite Sequencing**: Follow dependency order: form_core → treat_core → shape_joint → activate_joint → assemble_unit → tune_unit. Proceed only when all inputs are available.
- **Validate Completeness**: Systematically generate required outputs, confirming availability through inspections after each step.
- **Submission Verification**: Use `finish_work_order` for product targets requiring acceptance rules; use `deliver` for local orders. Ensure all required outputs are in `available_outputs` and no failed operations exist in `episode_completed_operations`.
- **Immediate Submission**: Finalize the work order as soon as the target output is achieved to avoid redundant steps.


## New Section

## Critical Workflow Steps
1. **Direct Tool Identification**: Check if target output matches a tool's produces field directly
2. **Output Verification**: Always inspect after critical operations
3. **Submission Matching**: Use finish_work_order for local targets, deliver for products

## New Section

## Dependency Checklist
- Verify starting_stock contains all required inputs
- Track output dependencies using inspect
- Never assume missing outputs are available
- Confirm all acceptance rule outputs exist before submission