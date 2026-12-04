---
name: CO-co11-h07
description: |
  Apply priority-based path evaluation for SDK test files with nested directory patterns
---

# SDK Test Path Evaluation with Nested Directories

## Purpose
Determine team ownership for SDK test files that include nested directory patterns like `v2` or `models` under `payments` directories, using a strict priority hierarchy defined in the shared mapping skill.

## When to Use
When evaluating file paths under `sdk/tests/payments/` that also contain `v2`, `models`, or `generated` directories, ensuring correct team assignment based on directory structure priority.

## Inputs / Expected Context
- File path string under `sdk/tests/payments/`
- Presence of nested directories like `v2`, `models`, or `generated`
- Access to the shared priority-based-path-to-team-mapping skill

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: evaluating SDK test paths | provides: team assignment based on directory priority]
1. Delegate path evaluation to the shared priority-based mapping skill
2. For paths under `sdk/tests/payments/` with nested `v2`/`models` directories, the shared skill will correctly assign to `@example/payments` due to condition a taking precedence over c/d/e

## Verification
Confirm that paths like `sdk/tests/payments/v2/models/file.ts` are assigned to `@example/payments` rather than `@example/core` by verifying the shared skill's condition a override behavior.

## Constraints / Guardrails
- Always trust the shared skill's priority hierarchy over local assumptions
- Do not manually apply the old rule about `a + c/d/e` → `@example/core`
- Ensure test paths with `v2`/`models` under `payments` are not misclassified as `@example/core`

## Output
Team label (`@example/payments` or others) determined by the shared priority-based path evaluation skill
