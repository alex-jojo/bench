---
name: CO-co05-h20
description: |
  Path evaluation for SDK tooling ownership using hierarchical rules
---

# Path Evaluation for SDK Tooling

## Purpose
Determine team ownership for file paths in the SDK tooling context by delegating to a prioritized hierarchical evaluation framework.

## When to Use
When evaluating file paths that may belong to @example/sdk-tooling, @example/core, or @example/quality based on directory structure and file attributes.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`)
- Knowledge of directory structure and file naming conventions

## Workflow
1. [reuse skill: hierarchical-path-evaluation | when: evaluating file path ownership | provides: team label based on hierarchical rules]
2. If the shared evaluation returns a team label, apply it directly.
3. For cases where the shared evaluation defaults to @example/core or @example/quality, verify if the path's structure (e.g., `orders`, `v1`) aligns with SDK infrastructure patterns.

## Verification
- Confirm the shared evaluation correctly identifies the team label based on the prioritized rules.
- Validate that the final label aligns with the SDK tooling's ownership conventions.

## Constraints / Guardrails
- Always prioritize the shared hierarchical evaluation over local assumptions.
- Avoid hardcoding default labels; rely on the shared skill's evaluation.
- Verify alignment with SDK infrastructure patterns when default labels are applied.

## Output
A team label (`@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the hierarchical evaluation of the file path.
