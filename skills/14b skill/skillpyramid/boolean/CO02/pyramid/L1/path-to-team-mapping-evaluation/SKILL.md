---
name: path-to-team-mapping-evaluation
description: |
  A hierarchical evaluation of file paths to determine team ownership based on directory patterns and filename extensions.
---

# Path-to-Team Mapping Evaluation

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a prioritized order.

## When to Use
When analyzing a file path to assign team ownership (e.g., `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`).

## Inputs / Expected Context
A file path string, with potential directory components like `sdk/src/`, `sdk/tests/`, `payments`, `generated`, `v2`, `models`, and filename extensions like `.py`.

## Workflow
1. **Check for test paths**: If the path starts with `sdk/tests/`, assign `@example/quality` immediately.
2. **Check for payments module**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check for generated/tooling directories**: If any directory component is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
4. **Check for Python files**: If the filename ends with `.py` and no prior conditions matched, assign `@example/core`.
5. **Default fallback**: If none of the above apply, assign `@example/core`.

## Verification
Test each condition in sequence using example paths to confirm the correct team label is applied according to the prioritized rules.

## Constraints / Guardrails
- The evaluation order is critical: earlier conditions override later ones.
- `sdk/tests/` paths always map to `@example/quality`, regardless of other components.
- `payments` directories under `sdk/src/` or `sdk/tests/` take precedence over `generated`, `v2`, or `models` directories.
- `.py` files only determine the label if no other conditions apply.

## Output
A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the evaluated path.
