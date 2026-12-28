---
name: CO-co01-h03
description: |
  Determines team ownership for file paths using systematic directory analysis and condition evaluation.
---

# CO-co01-h03: File Path Team Determination

## Purpose
Delegate file path analysis to a reusable skill that applies standardized team determination rules.

## When to Use
When evaluating team ownership for file paths based on directory structure and condition evaluation.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
[reuse skill: file-path-team-determination | when: analyzing file paths | provides: team determination based on directory structure and condition evaluation]

## Verification
- Confirm team assignments match expected outcomes from the provided examples.
- Validate that conditions are evaluated in the specified order.

## Constraints / Guardrails
- Reuse reference must follow the exact format specified.
- Original analysis logic is replaced with the reusable skill's implementation.
- No modifications to the original skill's structure or output are allowed.

## Output
The determined team ownership based on the file path analysis.
