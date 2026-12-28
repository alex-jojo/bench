---
name: CO-co01-h02
description: |
  Determines team ownership for file paths using the file-path-team-determination skill.
---

# CO-co01-h02

## Purpose
Delegate file path analysis to a reusable skill for consistent team determination.

## When to Use
When analyzing file paths to determine team ownership based on directory structure and condition evaluation.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
[reuse skill: file-path-team-determination | when: analyzing file path | provides: team determination based on path structure]

## Verification
- Test with sample paths from the skills provided to confirm team assignments.
- Ensure conditions are evaluated in the specified order.

## Constraints / Guardrails
- Conditions must be checked in the specified order.
- The default team (@example/core) applies only if none of the conditions are met.
- No external tools or dependencies are used.

## Output
The determined team ownership based on the file path analysis.
