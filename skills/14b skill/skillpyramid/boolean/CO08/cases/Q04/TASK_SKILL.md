# File-Path Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to the correct team using a prioritized set of conditions: `payments` module, `tests` prefix, and presence of `generated`, `v2`, or `models` directories. Default to `@example/sdk-tooling` if no conditions apply.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) and filename suffix, applying the first matching rule to select a team label.

## Retrieved Lessons
- **path-to-team-mapping-rules**: Provides foundation for hierarchical condition evaluation and team assignment logic. Key insights include:
  - Condition a (payments directory) takes precedence over condition b (tests prefix).
  - Presence of `generated`, `v2`, or `models` directories overrides condition b.
  - File extensions (e.g., `.py`) do not affect team assignment unless explicitly stated in conditions.

## Execution Checklist
1. **Parse path components**:
   - Split the path on `/` and identify the filename (`dispatch_codec.py`).
   - Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (Condition a).
   - Check if the path starts with `sdk/tests/` (Condition b).
   - Check if any directory component (at any depth) is `generated`, `v2`, or `models` (Conditions c/d/e).

2. **Apply conditions in order**:
   - If **Condition a** is met (`sdk/src/payments/` or `sdk/tests/payments/`), assign to `@example/payments`.
   - If **Condition b** is met (`sdk/tests/...` but not under `payments`), assign to `@example/quality`.
   - If **Conditions c/d/e** are met (any `generated`, `v2`, or `models` directory), assign to `@example/core`.
   - If **none** apply, default to `@example/sdk-tooling`.

3. **Verify constraints**:
   - Condition order strictly determines outcome.
   - Avoid assuming `@example/core` applies to `sdk/tests/` paths unless `generated`, `v2`, or `models` are present.

## Cautions
- The default team assignment (`@example/sdk-tooling`) may not align with actual repository policies.
- Condition order strictly determines outcome; ensure checks are performed in the correct sequence.
- Must handle all six facts exactly once across conditions.
- File extensions (e.g., `.py`) do not influence team assignment unless explicitly stated in conditions.

Current observations and environment feedback always override this skill.