---
name: CO-co12-h02
description: |
  Determines team ownership for file paths using shared logic for directory component analysis.
---

# CO-co12-h02

## Purpose
Identifies the correct team for a file path by delegating to a shared logic skill that evaluates directory components.

## When to Use
When determining team ownership for a file path that does not meet specific directory-based conditions.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
1. Use the shared logic skill to evaluate the file path against directory components.
2. The shared skill checks for `payments`, `tests`, `generated`, `v2`, or `models` in the path.
3. The first matching condition determines the team, with the default being `@example/sdk-tooling` when none apply.

## Verification
Confirm the team assignment by checking the output of the shared logic skill and ensuring it aligns with the file's directory structure.

## Constraints / Guardrails
- The shared logic skill must be used for all team determination.
- The default team is `@example/sdk-tooling` when no conditions are met.
- The file path must be analyzed in the context of the repository structure.

## Output
The team assigned based on the shared logic evaluation of the file path.

[reuse skill: downward-atomic-extraction-shared-part | when: evaluating file path components | provides: team determination logic]
