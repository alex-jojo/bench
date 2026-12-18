---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Proven successful strategies
- **Prioritize required processing steps**: Execute only operations directly needed for the target (e.g., shape_joint and calibrate_bench for product-vela).
- **Use inspection to verify progress**: Check available_outputs after critical operations to confirm prerequisites are met.
- **Submit immediately upon completion**: Avoid redundant actions by submitting as soon as all required outputs are available.


## New Section

## Output Sequence and Submission Validation
Process operations in the order required by the acceptance rule. Systematically build from core components to final packaging. Delay submission until all required outputs are available, confirmed via inspect tool reports.



## New Section

## Avoid Redundant Processing
Never reprocess outputs already present in starting_stock or previously completed. Use inspect tool to validate prerequisites before initiating operations.

## Submission Safety Check
- Always inspect() before submitting
- Verify all outputs in acceptance rules are present
- Confirm no processing steps are missing
- Use the correct submission tool (deliver/finish_work_order) based on task type


## Core Workflow Strategies

- **Track Prerequisite Dependencies**: Complete shape_joint and assemble_unit before calibrating the bench to ensure all required inputs are available for critical steps.
- **Prioritize Direct Target Operations**: Perform tune_unit early as it produces the critical tuning-station output required for final deliverables.

### Key Strategies
- **Check starting stock first**: Use pre-existing materials like `treated_core`/`formed_core` to avoid redundant processing.
- **Follow output sequence strictly**: Process in the order mandated by acceptance rules (e.g., `shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit`).
- **Validate completion**: Inspect `available_outputs` to confirm all required items exist before submission.

## Critical Workflow Steps
1. **Infer dependencies**: Use starting_stock and acceptance rules to determine processing order
2. **Process sequentially**: Complete prerequisites before each operation (e.g., form_core → treat_core → assemble_unit)
3. **Prioritize outputs**: Produce required outputs in the exact order specified in acceptance rules
4. **Validate completeness**: Inspect() after each major step to confirm available_outputs match expected dependencies
5. **Submit only when ready**: Use deliver/finish_work_order only after all acceptance rules are fully satisfied
