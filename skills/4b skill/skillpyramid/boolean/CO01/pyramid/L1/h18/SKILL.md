---
name: CO-co01-h18
description: |
  Determines team ownership for file paths using systematic directory analysis and condition evaluation.
---

# CO-co01-h18: File Path Team Determination

## Purpose
Delegate file path analysis to a reusable skill that applies standardized team determination rules.

## When to Use
When analyzing file paths to determine team ownership based on directory structure and condition evaluation.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
[reuse skill: file-path-team-determination | when: analyzing file path | provides: team determination]

## Verification
- Confirm team assignments match expected outcomes for test paths.
- Ensure conditions are evaluated in the specified order.

## Constraints / Guardrails
- Delegates to the canonical skill for consistent team determination.
- Maintains the required condition evaluation order.
- No local implementation of path analysis logic.

## Output
The determined team ownership based on the file path analysis.
