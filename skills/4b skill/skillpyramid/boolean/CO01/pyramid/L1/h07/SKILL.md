---
name: CO-co01-h07
description: |
  Delegates file path team determination to the shared capability for consistent team assignment based on directory structure.
---

# CO-co01-h07: File Path Team Determination

## Purpose
Determine team ownership by delegating to a shared capability that analyzes file paths according to structured conditions.

## When to Use
When assessing team ownership for file paths that start with `sdk/tests/` and have a `payments` directory immediately following.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
1. [reuse skill: file-path-team-determination | when: path starts with `sdk/tests/` and next directory is `payments` | provides: determine team based on path]
2. The shared skill evaluates all conditions in order and returns the correct team assignment.

## Verification
- Test with sample paths from the skills provided to confirm team assignments.
- Ensure the reuse reference correctly triggers the shared capability.

## Constraints / Guardrails
- The reuse reference must be triggered only when the path meets the specified conditions.
- The shared skill's conditions are evaluated in the specified order.
- No external tools or dependencies are used.

## Output
The determined team ownership based on the file path analysis.
