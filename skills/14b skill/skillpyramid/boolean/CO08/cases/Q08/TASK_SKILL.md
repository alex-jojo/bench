# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths in the `sdk/` directory to the correct team using prioritized conditions: `payments` module, `tests` prefix, and presence of `generated`, `v2`, or `models` directories. Default to `@example/sdk-tooling` if no conditions apply.

## Possible Strategies
1. **Check condition a** first: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition b** next: If the path starts with `sdk/tests/` (but not under `payments`), assign to `@example/quality`.
3. **Check for generated/v2/models** directories at any depth: If present, assign to `@example/core`.
4. **Default** to `@example/sdk-tooling` if none of the above apply.

## Retrieved Lessons
- [path-to-team-mapping-rules] provides the hierarchical condition evaluation pattern, emphasizing strict order: `a > b > c/d/e`, with `generated`, `v2`, or `models` overriding `b` but not `a`.

## Execution Checklist
- **Parse path components**: Split the path on `/` and identify the filename (`refund.ts` in this case).
- **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`? For `sdk/src/payments/v1/generated/models/refund.ts`, this is true.
- **If condition a is true**: Assign `@example/payments` immediately, ignoring later directories like `generated` or `models`.
- **If condition a is false**, check condition b: Does the path start with `sdk/tests/`? If so, assign `@example/quality` unless overridden by `generated`, `v2`, or `models`.
- **If neither a nor b apply**, check for `generated`, `v2`, or `models` at any depth. If found, assign `@example/core`.
- **Default**: If no conditions match, assign `@example/sdk-tooling`.

## Cautions
- **Strict condition order**: Always evaluate `a` before `b` and `c/d/e`. Condition `a` takes precedence over all others.
- **Ignore later directories**: Even if `generated` or `models` appear after `payments`, they do not override condition `a`.
- **File extensions**: `.ts` or `.py` do not affect team assignment unless explicitly stated in conditions.

Current observations and environment feedback always override this skill.