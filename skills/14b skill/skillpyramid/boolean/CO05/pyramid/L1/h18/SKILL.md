---
name: CO-co05-h18
description: |
  **Skill**: Delegates team assignment for files in `sdk/src`/`sdk/tests` with `generated`, `v2`, or `models` directories and `.py` files to the hierarchical path evaluation framework.
---

# File Ownership via Hierarchical Path Evaluation

## Purpose
Determine team ownership for files in `sdk/src` or `sdk/tests` with `generated`, `v2`, or `models` directories and `.py` extensions by reusing the `hierarchical-path-evaluation` shared atomic capability.

## When to Use
When evaluating file paths that match the pattern: `sdk/src/.../generated/.../file.py`, `sdk/tests/.../v2/.../file.py`, or similar combinations with `models` or `generated` directories and `.py` files.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/orders/v2/generated/codecs/dispatch_codec.py`)
- The `hierarchical-path-evaluation` skill must be available for reuse

## Workflow
1. **Reuse Hierarchical Evaluation**: [reuse skill: hierarchical-path-evaluation | when: file path matches `sdk/src`/`sdk/tests` with `generated`, `v2`, or `models` directories and ends in `.py` | provides: team label based on prioritized path analysis]
2. **Output Result**: Return the team label determined by the hierarchical evaluation.

## Verification
- Confirm the reuse reference correctly delegates to `hierarchical-path-evaluation` for paths matching `sdk/src`/`sdk/tests` with `generated`, `v2`, or `models` and `.py` files.
- Validate that the output aligns with the shared framework's priority rules (e.g., `payments` directories override `generated`/`models`).

## Constraints / Guardrails
- This skill only applies to files in `sdk/src` or `sdk/tests` with `generated`, `v2`, or `models` directories and `.py` files.
- The hierarchical evaluation framework must be evaluated in strict priority order (payments > generated/v2/models > test paths > default).

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the hierarchical path evaluation framework.
