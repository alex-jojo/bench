---
name: dependency-w01-r16
description: |
  Tuning-Station Output Production with Prerequisite Validation
---

# Tuning-Station Output Production with Prerequisite Validation

## Purpose
Produce the tuning-station output while ensuring prerequisite fulfillment through validated tool execution

## When to Use
When targeting output:tune_unit and needing to verify prerequisite fulfillment before execution

## Inputs / Expected Context
- Available outputs from prior processing steps
- Knowledge of required prerequisites for tune_unit
- Starting_stock containing relevant outputs

## Workflow
1. [reuse skill: direct-tool-execution | when: target output is explicitly tune_unit | provides: single-tool execution validation]
2. Inspect available_outputs to verify required prerequisites
3. Execute tune_unit only if all prerequisites are confirmed
4. Confirm output availability via inspection
5. Submit via finish_work_order when target output is achieved

## Verification
- Output:tune_unit is available in available_outputs after execution
- No missing_processing_prerequisite errors during execution
- Prerequisite validation step confirms all dependencies are met

## Constraints / Guardrails
- Requires explicit prerequisite validation before execution
- Cannot be used for operations with unmet prerequisites
- Repeating the operation scrapps the workpiece

## Output
The specific output produced by the executed tune_unit tool if prerequisites are met
