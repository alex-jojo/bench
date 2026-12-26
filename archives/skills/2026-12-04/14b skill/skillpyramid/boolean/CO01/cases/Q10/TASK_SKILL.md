# Ordered Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file based on hierarchical path conditions, prioritizing specific modules, test directories, and generated code directories.

## Possible Strategies
Evaluate the file path against ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (Condition a).
2. Check if the path starts with `sdk/tests/` (Condition b).
3. Check if any directory component is `generated`, `v2`, or `models` (Condition c/d/e).
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **ordered-hierarchical-path-team-assignment**: Provides the framework for condition-based team assignment.
- **hierarchical-path-team-assignment**: Confirms the priority order for path evaluation.
- **CO-co01-h06**: Highlights that test directories (`sdk/tests/`) are assigned to `@example/quality` unless overridden by deeper conditions (e.g., `generated`).
- **CO-co01-h13**: Emphasizes that `generated` directories override `sdk/tests/` paths for `@example/sdk-tooling`.

## Execution Checklist
1. **Check Condition a**: Split the path on `/`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.  
   - Example: `sdk/src/payments/v2/models/` → `@example/payments`.

2. **Check Condition b**: If the path starts with `sdk/tests/` (but not under `payments`), assign `@example/quality`.  
   - Example: `sdk/tests/orders/v1/custom/codecs/` → `@example/quality`.

3. **Check Condition c/d/e**: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.  
   - Example: `sdk/src/orders/v2/generated/models/` → `@example/sdk-tooling`.

4. **Default**: If none of the above apply, assign `@example/core`.  
   - Example: `sdk/src/orders/v1/custom/codecs/` → `@example/core`.

## Cautions
- **Strict Order**: Conditions must be evaluated in sequence; earlier conditions override later ones.
- **Depth-Insensitive Checks**: For `generated`, `v2`, or `models`, check all directory components, not just immediate parents.
- **File Extensions**: File extensions like `.py` are not explicitly evaluated unless part of Condition a.
- **Avoid Overriding Assumptions**: Ensure `generated` directories are prioritized over `sdk/tests/` paths when applicable.

Current observations and environment feedback always override this skill.