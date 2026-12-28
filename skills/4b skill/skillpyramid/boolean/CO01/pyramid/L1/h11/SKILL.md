---
name: CO-co01-h11
description: |
  Uses the file-path-team-determination skill to determine team ownership based on file path analysis.
---

# CO-co01-h11

## Purpose
Determine team ownership for a file path by delegating to the shared file path analysis skill.

## When to Use
When analyzing file paths to assign team ownership according to the specified conditions.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
[reuse skill: file-path-team-determination | when: analyzing file path | provides: team determination based on conditions]

## Verification
- Test with sample paths from the skills provided to confirm team assignments.
- Ensure conditions are evaluated in the specified order.

## Constraints / Guardrails
- Conditions must be checked in the specified order.
- The default team (@example/core) applies only if none of the conditions are met.
- No external tools or dependencies are used.

## Output
The determined team ownership based on the file path analysis.
