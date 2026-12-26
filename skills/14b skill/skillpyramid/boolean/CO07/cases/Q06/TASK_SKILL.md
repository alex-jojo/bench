# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four team labels (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`) using a structured evaluation of path components and repository rules.

## Possible Strategies
1. **Payments Module Check**: First verify if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` using the shared rule.
2. **Test Path Check**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Generated/Model/V2 Check**: If any directory component is `generated`, `v2`, or `models` **and** the file ends with `.py`, use fallback logic from retrieved skills.
4. **Default Assignment**: If none of the above apply, use `@example/core` as a fallback.

## Retrieved Lessons
- **sdk-path-to-payments-team**: Unconditionally maps paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to `@example/payments`.
- **CO-co07-h05**: Maps paths with `generated` directory components to `@example/payments` (provisionally).
- **CO-co07-h18**: Suggests `@example/core` for `sdk/src` paths with `generated` and `.py` unless explicitly tied to tooling.
- **CO-co07-h02**: Assigns `@example/quality` to paths starting with `sdk/tests/`.

## Execution Checklist
1. **Check Payments Module**: Use the `sdk-path-to-payments-team` rule to determine if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. If true, assign `@example/payments`.
2. **Check Test Path**: If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), assign `@example/quality`.
3. **Check Generated/Model/V2 + .py**:
   - If any directory component is `generated`, `v2`, or `models` **and** the file ends with `.py`, consider:
     - If `generated` is present, map to `@example/payments` (per CO-co07-h05).
     - If `models` is present, default to `@example/core` unless explicitly tied to tooling (per CO-co07-h18).
4. **Default to Core**: If none of the above conditions apply, assign `@example/core`.

## Cautions
- **Evaluation Order**: Conditions must be evaluated in strict sequence (payments → tests → generated/models + .py).
- **Ambiguity in Generated/Model Rules**: `generated` may map to `@example/payments` or `@example/core` depending on context. Use CO-co07-h18’s guidance for `generated` in `sdk/src`.
- **No Direct Rule for `models`**: The presence of `models` alone does not guarantee a team assignment. Use fallback logic unless explicitly tied to another condition.
- **Filename Extension**: `.py` is only a factor when combined with `generated`, `v2`, or `models`.

Current observations and environment feedback always override this skill.