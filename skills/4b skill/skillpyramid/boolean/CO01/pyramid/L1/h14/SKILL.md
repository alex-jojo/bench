---
name: CO-co01-h14
description: |
  Determines team ownership for file paths starting with sdk/src/payments/... using a reusable path analysis skill.
---

# CO-co01-h14: File Path Team Determination

## Purpose
Delegate team assignment for paths in sdk/src/payments/... to a standardized path analysis skill.

## When to Use
When evaluating team ownership for file paths in the sdk/src/payments/... directory structure.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
[reuse skill: file-path-team-determination | when: path starts with sdk/src/payments/... | provides: team assignment]

## Verification
- Confirm the reused skill correctly identifies @example/payments for paths in sdk/src/payments/...
- Ensure the reuse reference is properly integrated into the workflow.

## Constraints / Guardrails
- The reuse reference only applies to paths in sdk/src/payments/...
- The original manual checks are replaced with the standardized skill.
- No external tools or dependencies are used.

## Output
The determined team ownership based on the file path analysis.
