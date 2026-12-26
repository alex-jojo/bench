---
name: CO-co11-h16
description: |
  Delegate sdk/tests/ path analysis to shared priority-based team mapping.
---

# Priority-Based Assignment for SDK Tests (Rewritten)

## Purpose
Assign file paths starting with `sdk/tests/` to `@example/quality` by delegating to the shared priority-based-path-to-team-mapping logic.

## When to Use
When analyzing file paths that begin with `sdk/tests/` and need team assignment, relying on the shared hierarchy for final determination.

## Inputs / Expected Context
- A file path string starting with `sdk/tests/`
- Knowledge of directory components (`generated`, `v2`, `models`)
- Filename extension (e.g., `.test.ts`)

## Workflow
1. [reuse skill: priority-based-path-to-team-mapping | when: file path analysis | provides: team assignment]

## Verification
Validate that paths like `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` are assigned to `@example/quality` when they do not meet higher-priority conditions in the shared hierarchy.

## Constraints / Guardrails
- Only applies to paths explicitly starting with `sdk/tests/`.
- Relies entirely on the shared priority hierarchy for final determination.
- Does not override or reimplement the shared logic.

## Output
Team label `@example/quality` for paths starting with `sdk/tests/` that do not meet higher-priority conditions in the shared hierarchy.
