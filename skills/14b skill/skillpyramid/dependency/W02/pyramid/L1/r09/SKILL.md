---
name: dependency-w02-r09
description: |
  Product-Nova Assembly Workflow with Prerequisite Validation
---

# Product-Nova Assembly Workflow with Prerequisite Validation

## Purpose
Execute the required sequence of operations for product-nova assembly while ensuring all tool prerequisites are validated before execution to prevent irreversible workpiece scrapping.

## When to Use
When assembling product-nova following the strict sequence: activate_joint → calibrate_bench → form_core → shape_joint → assemble_unit → tune_unit, with explicit validation of required inputs for each step.

## Inputs / Expected Context
- Starting stock including `output:treat_core`
- Available outputs from prior processing steps
- Remaining work units ≥6 (one per step in the sequence)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. Execute activate_joint (requires `output:treat_core` for form_core)
3. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
4. Execute calibrate_bench (required for assemble_unit)
5. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
6. Execute form_core (required for assemble_unit)
7. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
8. Execute shape_joint (requires `output:activate_joint`)
9. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
10. Execute assemble_unit (requires all prior steps)
11. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
12. Execute tune_unit
13. Submit via finish_work_order after all steps complete

## Verification
Confirm all required inputs for each step are present in available_outputs using validate-prerequisites before executing any tool. Use inspection to verify output availability at each step.

## Constraints / Guardrails
- Cannot skip any steps in the sequence without risking workpiece scrapping
- Must validate prerequisites before each tool execution
- Repeating a completed operation will permanently scrap the workpiece

## Output
Confirmation that all steps are completed and submission is successful. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
