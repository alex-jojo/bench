---
name: hierarchical-path-evaluation
description: |
  Prioritized evaluation of directory components and file attributes to determine team ownership based on hierarchical path analysis.
---

# Hierarchical Path Evaluation

## Purpose
Determine team ownership for a file path by evaluating conditions in a strict priority order: payments directories first, followed by generated/v2/models directories, then test paths, and finally default labels.

## When to Use
When evaluating file paths to assign ownership to teams like @example/payments, @example/sdk-tooling, @example/core, or @example/quality based on directory structure and file attributes.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Knowledge of directory structure and file naming conventions

## Workflow
[reuse skill: hierarchical-path-evaluation | when: path evaluation needed | provides: team ownership determination]
1. **Check Payments Module**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` immediately, overriding all other conditions.
2. **Evaluate Generated/Tooling Directories**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling` unless overridden by earlier conditions.
3. **Test Files**: If the path starts with `sdk/tests/` and does not meet earlier conditions, assign to `@example/core` or `@example/quality` based on additional attributes (e.g., `.py` files may trigger `@example/quality`).
4. **Default Assignment**: If none of the above conditions are met, default to `@example/core` or `@example/quality` based on file attributes or other contextual rules.

## Verification
- Confirm that the first-matching condition is applied (e.g., `payments` directories take precedence over `generated`/`models`).
- Validate that the final team assignment aligns with the prioritized rules for the given path.

## Constraints / Guardrails
- Conditions must be evaluated in strict order; higher-priority rules (e.g., `payments`) override lower ones (e.g., `generated`/`models`).
- File extensions (e.g., `.py`) may influence team assignment but are secondary to directory-based rules.
- Avoid assuming default labels without explicit rule validation.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the hierarchical evaluation of the file path.
