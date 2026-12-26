---
name: dependency-w02-r08
description: |
  Assembly and Packaging Sequence for Product Delivery with Prerequisite Validation
---

# Assembly and Packaging Sequence for Product Delivery

## Purpose
Execute the required processing sequence for product delivery while ensuring all tool prerequisites are validated before execution to prevent irreversible workpiece failure.

## When to Use
When preparing to deliver a product via `deliver`, after completing the sequence of `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` with proper prerequisite validation for each step.

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Remaining work units (≥1 for each processing step)
- Starting stock with pre-existing outputs (`output:activate_joint`, `output:form_core`, `output:treat_core`) if applicable

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation] for each required tool in the sequence (`shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`)
2. Execute the validated tool in sequence:
   - Run `shape_joint` (requires `output:activate_joint`)
   - Run `calibrate_bench` (requires no inputs)
   - Run `assemble_unit` (requires `output:calibrate_bench`)
   - Run `tune_unit` (requires `output:assemble_unit`)
   - Run `package_unit` (requires `output:tune_unit`)
3. After completing `package_unit`, submit via `deliver` to finalize delivery

## Verification
Confirm that:
- Each tool's required inputs are validated via `validate-prerequisites` before execution
- The processing sequence follows the required order with no skipped steps
- `deliver` is only called after `package_unit` completes successfully

## Constraints / Guardrails
- Cannot skip `package_unit` before delivery (observed failure case)
- Repeating any step after completion will scrap the workpiece
- Prerequisite validation must occur before each tool execution

## Output
A delivered product with all required processing steps completed in sequence, validated for prerequisites at each stage
