---
name: hierarchical-path-to-team-mapping
description: |
  A prioritized hierarchical evaluation of file paths to determine team ownership based on directory patterns and filename extensions.
---

# Hierarchical Path-to-Team Mapping

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a strict hierarchical order, where earlier conditions override later ones.

## When to Use
When analyzing a file path to assign team ownership (e.g., `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`).

## Inputs / Expected Context
A file path string with potential directory components like `sdk/src/`, `sdk/tests/`, `payments`, `generated`, `v2`, `models`, and filename extensions like `.py`.

## Workflow
1. **Test Paths First**: If the path starts with `sdk/tests/`, assign `@example/quality` immediately. This takes precedence over all other conditions.
2. **Payments Module Check**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`. This overrides generated/tooling directories.
3. **Generated/Tooling Directories**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign `@example/sdk-tooling`. This overrides `.py` file checks.
4. **Python Files**: If the filename ends with `.py` and no prior conditions matched, assign `@example/core`.
5. **Default Fallback**: If none of the above apply, assign `@example/core`.

## Verification
Test each condition in sequence using example paths to confirm the correct team label is applied according to the prioritized rules.

## Constraints / Guardrails
- Evaluation order is strictly enforced: earlier conditions override later ones.
- `sdk/tests/` paths always map to `@example/quality`, regardless of other components.
- `payments` directories under `sdk/src/` or `sdk/tests/` take precedence over `generated`, `v2`, or `models` directories.
- `.py` files only determine the label if no other conditions apply.
- All directory pattern checks (e.g., `generated`, `v2`, `models`) apply at any depth in the path.

## Output
A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the evaluated path.
