# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## Possible Strategies
Evaluate file paths in strict order: check for `payments` module first, then test files, then generated/models/.py files, and default to core if none match. Use retrieved lessons to resolve conflicts between conditions.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritize condition evaluation order and use specific team mappings
- **ordered-path-team-assignment**: Evaluate path against a prioritized set of conditions
- **CO-co03-h08**: Handle generated/models directories and .py files
- **CO-co03-h18**: When `models` is present in the path, assign to `@example/core` even if it would otherwise match `@example/sdk-tooling`

## Execution Checklist
1. **Check for Payments Module**:
   - Split the path on `/`. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - If true, assign `@example/payments` immediately.

2. **Check for Test Files**:
   - If the path starts with `sdk/tests/`:
     - Check if any directory component is `generated`, `v2`, or `models` (at any depth) AND the filename ends with `.py`.
     - If true, assign `@example/sdk-tooling`.
     - If false, assign `@example/quality`.

3. **Check for Generated/Model Files**:
   - If any directory component is `generated`, `v2`, or `models` (at any depth) AND the filename ends with `.py`:
     - **Except**: If `models` is present in the path, assign `@example/core` instead of `@example/sdk-tooling` (per CO-co03-h18).
     - If not, assign `@example/sdk-tooling`.

4. **Default Assignment**:
   - If none of the above conditions are met, assign `@example/core`.

## Cautions
- Condition evaluation order is critical to correct team assignment. Always check `payments` first, then `sdk/tests/`, then `generated/models/.py`.
- The presence of `models` in the path (even if combined with `.py`) maps to `@example/core` (per CO-co03-h18), overriding the general `generated/models/.py` rule.
- Default to `@example/core` only when no other conditions are met.
- Generated directories may indicate tooling ownership, but exceptions exist (e.g., `models` maps to core).

Current observations and environment feedback always override this skill.