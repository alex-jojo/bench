# Codeowners Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on directory structure, prioritizing core for generated/v2/models components, payments for payments directories, quality for tests directories, and sdk-tooling as a fallback.

## Possible Strategies
1. Check if the path contains `generated`, `v2`, or `models` directories at any depth (condition c/d/e) → map to `@example/core`.
2. Check if the path starts with `sdk/tests/` (condition b) → map to `@example/quality`.
3. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a) → map to `@example/payments`.
4. If none of the above conditions are met, default to `@example/sdk-tooling`.

## Retrieved Lessons
- **CO-co05-h18**: Paths with `generated`, `v2`, or `models` directories (e.g., `sdk/src/orders/v2/generated/codecs/dispatch_codec.py`) map to `@example/core`.
- **CO-co05-h13**: Paths starting with `sdk/tests/` (e.g., `sdk/tests/orders/v2/generated/models/dispatch.test.ts`) map to `@example/quality`.
- **CO-co05-h02**: Paths not meeting any conditions (e.g., `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`) default to `@example/core`.
- **SDK-tooling-payments**: Prioritize `generated/v2/models` directories over `payments` or `tests` directories for `@example/core`.

## Execution Checklist
1. **Check for generated/v2/models**: If any directory component is exactly `generated`, `v2`, or `models` at any depth, assign `@example/core`.
2. **Check for payments directory**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check for tests directory**: If the path starts with `sdk/tests/`, assign `@example/quality`.
4. **Default**: If none of the above conditions apply, assign `@example/sdk-tooling`.

## Cautions
- **Condition order matters**: Evaluate conditions in strict order (a → b → c/d/e). Overriding conditions (e.g., `generated` directories) may change the mapping.
- **Nested directories**: `generated` or `models` in subdirectories still trigger `@example/core`.
- **Filename endings**: `.py` files default to `@example/core` unless overridden by directory conditions.
- **Ambiguity**: In cases where multiple conditions apply (e.g., `sdk/tests/payments/`), prioritize `@example/quality` over `@example/payments` based on observed feedback.