---
name: CO-co03-h06
description: |
  **Skill:**
---

Triggers ordered-path-evaluation for paths containing `generated` at any depth, relying on the shared evaluation logic to assign ownership to `@example/sdk-tooling` when condition c is met.

# CO-co03-h06

## Purpose
Trigger the ordered-path-evaluation skill for file paths containing the `generated` directory component at any depth, allowing the shared logic to determine team ownership.

## When to Use
When evaluating file paths that contain the `generated` directory component at any depth, requiring assignment to `@example/sdk-tooling` based on the shared evaluation logic.

## Inputs / Expected Context
- A file path to evaluate
- The presence of the `generated` directory component at any depth in the path

## Workflow
[reuse skill: ordered-path-evaluation | when: path contains `generated` | provides: team ownership based on condition c]
- Use the ordered-path-evaluation skill to apply conditions a → b → c → d → e → f in sequence.
- The shared logic will assign `@example/sdk-tooling` if condition c is met, overriding other conditions as required.

## Verification
- Confirm that ordered-path-evaluation correctly identifies `generated` paths as `@example/sdk-tooling`.
- Ensure no other conditions override the `generated` check in the evaluation sequence.

## Constraints / Guardrails
- Only applies to paths with `generated` at any depth; other conditions are handled by the shared evaluation.
- Does not assume `@example/quality` for `sdk/src/` paths unless explicitly covered by condition b.

## Output
- `@example/sdk-tooling` if the path contains `generated` at any depth, determined through the ordered-path-evaluation workflow.
