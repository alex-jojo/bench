---
name: CO-co01-h17
description: |
  Determines team ownership for files starting with sdk/tests/ by delegating to the file path analysis skill.
---

# CO-co01-h17

## Purpose
Delegate file path analysis to a shared skill to determine team ownership when the path starts with sdk/tests/.

## When to Use
When evaluating team ownership for files in the sdk/tests/ directory structure.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
[reuse skill: file-path-team-determination | when: path starts with sdk/tests/ | provides: team assignment based on path analysis]

## Verification
- Confirm team assignment matches expected results for paths in the sdk/tests/ directory.
- Ensure the reuse reference correctly delegates to the shared skill.

## Constraints / Guardrails
- The reuse reference must be applied only when the path starts with sdk/tests/.
- No modifications to the shared skill's logic are allowed.
- The shared skill's conditions must be evaluated in the specified order.

## Output
The determined team ownership based on the file path analysis.
