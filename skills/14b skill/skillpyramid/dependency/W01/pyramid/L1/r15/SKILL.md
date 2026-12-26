---
name: dependency-w01-r15
description: |
  Validate tuning-unit prerequisites with direct tool execution
---

# Tuning-Unit Prerequisite Validation with Direct Execution

## Purpose
Ensure required outputs are available before executing tune_unit, leveraging direct tool execution for foundational steps

## When to Use
When preparing to execute tune_unit and needing to validate its prerequisites through direct tool execution steps

## Inputs / Expected Context
- Available_outputs from prior processing steps
- Known prerequisite requirements for tune_unit (e.g., form_core, assemble_unit)
- Starting_stock containing relevant outputs

## Workflow
1. [reuse skill: direct-tool-execution | when: required output is explicitly a single tool result | provides: direct tool output]
2. Inspect available_outputs to verify required prerequisites for tune_unit
3. Execute tune_unit only if all prerequisites are met through direct tool execution

## Verification
- All required outputs for tune_unit are present in available_outputs
- No missing_processing_prerequisite errors during execution
- tune_unit output is available in available_outputs after execution

## Constraints / Guardrails
- Cannot be used for operations without defined prerequisites
- Fails irreversibly if prerequisites are missing
- Must be executed before the dependent operation

## Output
Confirmation that all required prerequisites are met for tune_unit execution
