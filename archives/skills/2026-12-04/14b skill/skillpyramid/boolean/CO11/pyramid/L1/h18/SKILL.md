---
name: CO-co11-h18
description: |
  Apply priority-based path evaluation with test directory overrides for team assignment.
---

# Path-to-Team Mapping with Test Directory Priority

## Purpose
Determine team ownership for file paths using a strict priority hierarchy, with specialized handling for test directories through shared logic.

## When to Use
When evaluating file paths that may belong to @example/payments, @example/sdk-tooling, @example/quality, or @example/core, particularly in test directories requiring override logic.

## Inputs / Expected Context
- A file path string
- Knowledge of directory structure components (`payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: evaluating file path ownership | provides: team label based on path hierarchy]

## Verification
Confirm that paths matching condition a (payments directory) are prioritized over generated/v2/models in test directories. Validate that .py files in test directories with generated/v2/models are correctly labeled @example/sdk-tooling via the shared logic.

## Constraints / Guardrails
- Rely on the shared priority order: payments > test directories with generated/v2/models + .py > generated/v2/models in non-test paths > default to quality
- Do not assume .py files in non-test paths with generated/v2/models map to sdk-tooling
- Maintain explicit test directory handling as enforced by the shared skill's condition b

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) based on the shared priority hierarchy with test directory overrides
