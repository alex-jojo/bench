---
name: CO-co02-h17
description: |
  Delegates payments module team determination logic to payments-core-logic for file paths under sdk/src/payments/v2/custom/models/
---

# CO-co02-h17: Payments V2 Custom Models Team Determination

## Purpose
Delegates payments module team determination logic to a shared core skill for file paths under sdk/src/payments/v2/custom/models/

## When to Use
- When the file path is under sdk/src/payments/v2/custom/models/
- When versioning (v2) or generated/models components are present in the path
- As a specialized delegate for v2 custom models in payments module

## Inputs / Expected Context
- File path relative to sdk/src/ or sdk/tests/
- Directory structure containing payments, v2, custom, models
- Filename extension (e.g., .py, .ts)

## Workflow
[reuse skill: payments-core-logic | when: file path under sdk/src/payments/v2/custom/models/ | provides: payments module team determination with v2 versioning]

## Verification
- Confirm that the core logic correctly delegates to @example/core for v2 custom models
- Validate that the reuse reference properly applies the shared team determination rules

## Constraints / Guardrails
- Delegates to payments-core-logic for all cases
- Does not handle versioning or generated/models directly
- Maintains clarity in path interpretation for team determination

## Output
Reuse reference to payments-core-logic for determining team ownership of payments module files with v2 versioning
