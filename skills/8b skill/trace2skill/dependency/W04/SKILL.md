---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Key Workflow Steps
1. **Verify prerequisites**: Use `inspect` to confirm all required inputs exist in available_outputs or starting_stock. Cross-reference with acceptance rules for target outputs.
2. **Prioritize target alignment**: Execute only operations directly contributing to the deliverable's acceptance rules. Use `inspect` to track completed operations and avoid redundant steps.
3. **Systematic validation**: Regularly check available_outputs, remaining resources, and prerequisite outputs for dependent tools. Confirm all required outputs are available before submission.
4. **Avoid premature submission**: Ensure complete fulfillment of acceptance rules by validating all required outputs exist in available_outputs before using `deliver` or `finish_work_order`.


### Warning: Common Pitfalls
- Premature submission attempts will fail
- Irrelevant processing steps consume work units unnecessarily
- Missing prerequisites cause processing failures
- Always inspect available_outputs before proceeding


## Critical Workflow Steps

### Critical Workflow Steps
- **Dependency Check**: Verify starting_stock before processing. Check for pre-processed outputs like 'formed core', 'treated core'.
- **Minimal Processing**: Execute only missing steps in dependency chains (e.g., treat_core → form_core → activate_joint → shape_joint → assemble_unit → tune_unit → package_unit).
- **Submission Rule**: Use `finish_work_order` for local targets requiring specific outputs; use `deliver` for product orders.
- **Sequence Enforcement**: Follow proven sequences to prevent ordering errors. Always inspect available_outputs after each processing step.

## Processing Sequence Validation

1. Check starting_stock against trajectory step 1 outputs
2. Execute processing steps in required_output order
3. Validate each output through inspection before proceeding
4. Confirm all acceptance rule outputs exist before submission