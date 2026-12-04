---
name: CO-co03-h11
description: |
  Skill for Path-to-Team Mapping using ordered evaluation
---

# Path-to-Team Mapping with Ordered Evaluation

## Purpose
Delegate file path ownership determination to the ordered-path-evaluation skill, which systematically applies conditions a through f in sequence to assign the correct team label.

## When to Use
When evaluating a file path's team ownership based on its directory structure and filename, following the structured evaluation order of conditions a to f.

## Inputs / Expected Context
- A file path to evaluate
- The ordered-path-evaluation skill must be available for reuse

## Workflow
1. **Reuse the ordered-path-evaluation skill** to determine the team ownership based on the file path's characteristics.
2. The evaluation follows the predefined order of conditions a → b → c → d → e → f, ensuring the first matching condition dictates the team label.

## Verification
- Confirm that the ordered-path-evaluation skill is correctly referenced and applied.
- Ensure that the evaluation order (a → b → c → d → e → f) is preserved through the reuse reference.
- Validate that the team label returned by ordered-path-evaluation aligns with the expected outcome for the given file path.

## Constraints / Guardrails
- The ordered-path-evaluation skill must be the sole determinant of team assignment.
- No additional conditions or overrides are allowed beyond those defined in the shared skill.
- Default to `@example/core` only when all conditions fail, as per the shared logic.

## Output
- A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) determined by the ordered-path-evaluation skill based on the first true condition in the evaluation sequence.

[reuse skill: ordered-path-evaluation | when: evaluating file path ownership | provides: team label based on path conditions]
