# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to the correct team using a prioritized set of conditions: `payments` module, `tests` prefix, and presence of `generated`, `v2`, or `models` directories. Default to `@example/sdk-tooling` if no conditions apply.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to select the appropriate team label, defaulting to core if no conditions match.

## Retrieved Lessons
- **path-to-team-mapping-rules**: Provides hierarchical condition evaluation pattern. Conditions are evaluated in strict order: `payments` module (a) takes precedence, followed by `tests` prefix (b), then presence of `generated`, `v2`, or `models` (c/d/e). If none apply, default to `@example/sdk-tooling`.

## Execution Checklist
1. **Split path components**: Break the file path into directory and filename components.
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
3. **Check condition b**: If the path starts with `sdk/tests/` (but not `payments`), assign to `@example/quality`.
4. **Check condition c/d/e**: If the path contains `generated`, `v2`, or `models` at any depth (not immediately after `sdk/src/` or `sdk/tests/`), assign to `@example/core`.
5. **Default**: If none of the above apply, assign to `@example/sdk-tooling`.

## Cautions
- **Condition order matters**: `payments` (a) takes precedence over `tests` (b), and presence of `generated`, `v2`, or `models` (c/d/e) overrides `tests` (b) but not `payments` (a).
- **Directory depth**: For `generated`, `v2`, or `models`, a match at any depth is sufficient, not just the immediate parent.
- **File extension**: `.py` does not influence team assignment unless explicitly stated in conditions.
- **Fallback only**: `@example/sdk-tooling` is a last-resort fallback for unclassified paths.

Current observations and environment feedback always override this skill.