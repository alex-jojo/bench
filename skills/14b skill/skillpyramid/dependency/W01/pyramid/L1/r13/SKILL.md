---
name: dependency-w01-r13
description: |
  Validate prerequisite dependencies for assembly operations
---

# Assembly-Station Output Production with Prerequisite Validation

## Purpose
Ensure required outputs (like form_core) are available before executing assemble_unit, which depends on them

## When to Use
Before executing assemble_unit when form_core is a known prerequisite

## Inputs / Expected Context
- Available_outputs from prior processing steps
- Known prerequisite relationship between form_core and assemble_unit
- Starting_stock containing form_core output

## Workflow
1. [reuse skill: direct-tool-execution | when: executing form_core | provides: output:form_core]
2. Inspect available_outputs to confirm form_core is present
3. Execute assemble_unit only if form_core is available
4. Confirm output availability via inspection

## Verification
- form_core is present in available_outputs before assemble_unit execution
- No missing_processing_prerequisite errors during assemble_unit execution

## Constraints / Guardrails
- Cannot proceed without form_core in available_outputs
- Fails irreversibly if prerequisites are missing
- Must be executed before the dependent operation

## Output
Confirmation that form_core prerequisite is met for assemble_unit execution
