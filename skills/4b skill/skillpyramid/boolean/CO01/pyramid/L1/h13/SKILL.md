---
name: CO-co01-h13
description: |
  Determines team ownership for file paths using systematic directory analysis and condition evaluation.
---

# CO-co01-h13: File Path Team Determination

## Purpose
Delegate file path analysis to a standardized skill for consistent team ownership determination.

## When to Use
When evaluating team ownership for a file path based on directory structure and condition evaluation.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
[reuse skill: file-path-team-determination | when: analyzing file path | provides: team ownership determination]

## Verification
- Test with sample paths from the skills provided to confirm team assignments.
- Ensure conditions are evaluated in the specified order.

## Constraints / Guardrails
- Conditions must be checked in the specified order.
- The default team (@example/core) applies only if none of the conditions are met.
- No external tools or dependencies are used.

## Output
The determined team ownership based on the file path analysis.
