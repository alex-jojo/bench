# Path to Team Mapping for CODEOWNERS Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file ownership to one of four teams (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`) based on path analysis using CODEOWNERS rules.

## Possible Strategies
1. **Payments Module Check**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` unconditionally.
2. **Test Path Check**: If path starts with `sdk/tests/` but not under `payments`, assign to `@example/quality`.
3. **Generated/Model/Versioned Files**: If path contains `generated`, `v2`, or `models` at any depth and ends with `.py`, consider `@example/sdk-tooling` or `@example/core` based on context.
4. **Default**: Assign to `@example/core` if none of the above apply.

## Retrieved Lessons
- **sdk-path-to-payments-team**: Direct mapping for paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to `@example/payments`.
- **CO-co07-h18**: Files in `generated` directories with `.py` extensions may require context to distinguish between `@example/core` and `@example/sdk-tooling`.
- **CO-co07-h02**: Paths starting with `sdk/tests/` (excluding `payments`) map to `@example/quality`.
- **CO-co07-h05**: Presence of `generated` at any depth may map to `@example/payments` if confirmed by feedback.

## Execution Checklist
1. **Check for Payments Module**:
   - Confirm path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
   - If true, assign `@example/payments` immediately (overrides all other conditions).

2. **Check for Test Paths**:
   - If path starts with `sdk/tests/` but not under `payments`, assign `@example/quality`.

3. **Check for Generated/Model/Versioned Files**:
   - If path contains `generated`, `v2`, or `models` at any depth and ends with `.py`, consider context:
     - If explicitly tied to SDK generation tooling (e.g., `sdk/tooling/`), assign `@example/sdk-tooling`.
     - Otherwise, default to `@example/core`.

4. **Default Assignment**:
   - If none of the above apply, assign `@example/core`.

## Cautions
- **Evaluation Order**: Always check for `payments` module paths first, then test paths, then generated/model/versioned files.
- **Ignore Later Payments Directories**: Even if later directories contain `payments`, the immediate directory after `sdk/src/` or `sdk/tests/` determines the module.
- **Generated Files Context**: Presence of `generated` does not guarantee `@example/sdk-tooling`—context (e.g., tooling vs. infrastructure) is critical.
- **V1 vs V2 Distinction**: `v1` directories are not inherently different from `v2` unless explicitly stated in rules.

Current observations and environment feedback always override this skill.