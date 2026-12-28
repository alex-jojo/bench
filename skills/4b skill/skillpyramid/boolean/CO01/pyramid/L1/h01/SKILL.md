---
name: CO-co01-h01
description: |
  [reuse skill: file-path-team-determination | when: path starts with sdk/src/payments/... | provides: team determination based on path structure]
---

# CO-co01-h01

## Purpose
Determine team ownership for files in the sdk/src/payments/ directory using a standardized path analysis workflow.

## When to Use
When analyzing file paths within the sdk/src/payments/ directory to assign team ownership.

## Inputs / Expected Context
- A file path string starting with sdk/src/payments/...

## Workflow
1. Delegate team determination to the file-path-team-determination skill for structured analysis.
2. The skill systematically evaluates path components against predefined conditions to identify the correct team.

## Verification
- Confirm team assignments match the expected outcomes from the file-path-team-determination skill.
- Validate that conditions are evaluated in the specified order as defined in the shared part.

## Constraints / Guardrails
- Relies on the file-path-team-determination skill's ordered condition evaluation.
- No manual overrides allowed; follows the standardized path analysis process.
- Ensures consistency across all files in the sdk/src/payments/ directory.

## Output
The determined team ownership based on the file path analysis.
