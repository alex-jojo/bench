---
name: CO-co02-h15
description: |
  Determines team ownership for test files under sdk/tests/ directories using shared payments logic
---

# Test File Team Determination

## Purpose
Delegates team ownership determination for test files under sdk/tests/ directories using shared payments logic

## When to Use
- When the file path starts with sdk/tests/
- When versioning or generated/models components are present in the path
- As a reusable component for test file team determination

## Inputs / Expected Context
- File path relative to sdk/tests/
- Directory structure containing payments, v2, generated, or models
- Filename extension (e.g., .py, .ts)

## Workflow
1. [reuse skill: payments-core-logic | when: path starts with sdk/tests/ | provides: team determination based on conditions a, c, d, e]
2. Use output from payments-core-logic to determine team ownership

## Verification
- Confirm that the reuse reference correctly delegates to payments-core-logic
- Validate that team determination follows the shared conditions workflow
- Ensure that versioning and generated/models components are handled as contextual modifiers

## Constraints / Guardrails
- Do not handle path interpretation directly; delegate to shared logic
- Ensure that payments directory checks take precedence over other conditions
- Maintain clarity in path interpretation to avoid conflicts between conditions

## Output
Reuse reference to payments-core-logic for team determination based on file path structure
