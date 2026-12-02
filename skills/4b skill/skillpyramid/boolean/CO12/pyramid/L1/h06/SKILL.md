---
name: CO-co12-h06
description: |
  Determines team ownership based on file path components using shared logic.
---

# CO-co12-h06

## Purpose
Delegates team ownership determination to a shared utility skill based on file path analysis.

## When to Use
When analyzing file paths to identify team ownership, use this skill to invoke the shared logic for path component evaluation.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
1. Analyze the file path to identify relevant directory components.
2. [reuse skill: downward-atomic-extraction-shared-part | when: path analysis | provides: team determination logic]
3. The shared skill evaluates conditions in order (a, b, c, d, e) and returns the assigned team.
4. Use the returned team assignment for ownership determination.

## Verification
Confirm the team assignment by checking the output of the shared skill's evaluation.

## Constraints / Guardrails
- The shared skill's conditions are evaluated in strict order.
- The default team (@example/core) is used only when no conditions are met.
- The original path logic is replaced with a delegated reuse reference.

## Output
The team assigned based on the shared skill's evaluation of the file path components.
