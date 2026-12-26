---
name: CO-co03-h01
description: |
  File ownership assignment using ordered path evaluation
---

# File Ownership Assignment via Ordered Evaluation

## Purpose
Determine the correct team ownership for a file path by delegating to a structured evaluation workflow.

## When to Use
When evaluating file paths for team ownership mapping, specifically for paths under `sdk/src/payments/`.

## Inputs / Expected Context
- A file path to evaluate
- Knowledge of the structured condition evaluation order (a → b → c/d/e/f)

## Workflow
1. [reuse skill: ordered-path-evaluation | when: file path evaluation | provides: team ownership determination]
2. For paths under `sdk/src/payments/`, the evaluation will prioritize condition a and assign to `@example/payments` as demonstrated in Trajectory H01.

## Verification
- Confirm the example path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` correctly maps to `@example/payments` via condition a.
- Ensure incorrect submissions like `@example/quality` are ruled out for matching condition a paths.

## Constraints / Guardrails
- The ordered evaluation workflow must be followed strictly.
- Condition a takes precedence for `sdk/src/payments/` paths.

## Output
- Team label (`@example/payments`, `@example/quality`, etc.) based on the ordered evaluation of path conditions.
