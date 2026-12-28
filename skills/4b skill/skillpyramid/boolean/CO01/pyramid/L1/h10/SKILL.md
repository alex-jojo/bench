---
name: CO-co01-h10
description: |
  Determines team ownership for file paths using the shared file path analysis skill.
---

# CO-co01-h10

## Purpose
Delegate file path analysis to a shared capability for consistent team determination.

## When to Use
When assessing team ownership for file paths that require directory structure and condition evaluation.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
[reuse skill: file-path-team-determination | when: analyzing file paths | provides: team ownership determination]

## Verification
- Confirm team assignments match expected outcomes for tested paths.
- Ensure the shared skill's conditions are applied in the correct order.

## Constraints / Guardrails
- Relies on the shared skill's ordered condition evaluation.
- Does not reimplement path analysis logic.
- Preserves the default team assignment when no conditions are met.

## Output
The determined team ownership based on the file path analysis.
