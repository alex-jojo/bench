---
name: CO-co03-h05
description: |
  **Override rule for generated/v2/models directories in path evaluation**
---

# Generated/Model Directory Priority Rule

## Purpose
Ensure paths containing `generated`, `v2`, or `models` at any depth are assigned to **@example/sdk-tooling** even if they match earlier conditions (a or b).

## When to Use
When evaluating file paths that may contain `generated`, `v2`, or `models` directories at any depth, overriding earlier condition matches.

## Inputs / Expected Context
- File path to evaluate
- [reuse skill: ordered-path-evaluation | when: base evaluation | provides: team ownership determination]

## Workflow
1. [reuse skill: ordered-path-evaluation | when: base evaluation | provides: team ownership determination]

## Verification
- Confirm paths like `sdk/tests/orders/v1/custom/models/dispatch.test.ts` correctly map to **@example/sdk-tooling**
- Ensure override logic prevents **@example/quality** assignments for paths with `models`/`generated`/`v2`

## Constraints / Guardrails
- Only applies to paths that would otherwise be assigned **@example/quality** or **@example/payments**
- Does not affect paths matching condition a (payments directory) unless they also contain `generated`/`v2`/`models`

## Output
- **@example/sdk-tooling** for paths containing `generated`, `v2`, or `models` at any depth, overriding earlier condition matches
- Default fallback to ordered-path-evaluation result for all other cases
