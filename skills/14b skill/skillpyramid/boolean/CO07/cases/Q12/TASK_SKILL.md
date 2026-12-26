# Codeowners Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for files in a repository based on path patterns and CODEOWNERS-style rules.

## Possible Strategies
Evaluate path components against ordered conditions (payments module check, test directory check, generated/v2/models presence) to determine team ownership.

## Retrieved Lessons
- **sdk-path-to-payments-team**: Maps paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to `@example/payments`.
- **CO-co07-h02**: Assigns paths starting with `sdk/tests/` to `@example/quality` unless the payments module rule applies.
- **CO-co07-h05**: Associates paths with `generated` directories to `@example/payments` in some cases.

## Execution Checklist
1. **Check payments module condition (a)**:
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` unconditionally.
2. **Check test directory condition (b)**:
   - If the path starts with `sdk/tests/` and the payments module rule does not apply, assign `@example/quality`.
3. **Check generated/v2/models presence (c/d/e)**:
   - If the path contains `generated`, `v2`, or `models` at any depth, assign `@example/sdk-tooling`.
4. **Default assignment**:
   - If none of the above conditions apply, assign `@example/core`.

## Cautions
- Condition evaluation order is critical: (a) > (b) > (c/d/e).
- File extensions (like `.py`) are not directly used in team determination.
- The presence of `generated`, `v2`, or `models` directories at any depth triggers `@example/sdk-tooling` if no higher conditions apply.

Current observations and environment feedback always override this skill.