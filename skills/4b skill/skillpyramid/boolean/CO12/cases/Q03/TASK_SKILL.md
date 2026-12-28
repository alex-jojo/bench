# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using repository-specific rules. The agent must evaluate the file path against a hierarchy of conditions (a, b, c) and default rules.

## Possible Strategies
1. Check if the path meets condition a (payments directory).
2. Check if the path meets condition b (sdk/tests prefix).
3. Check if any directory component matches c (generated), d (v2), or e (models).
4. Use default if no conditions apply.
5. Consider filename properties (f) if conditions fail.

## Retrieved Lessons
- **CO-co12-h04**: Paths with `v2` in any directory component are mapped to `@example/sdk-tooling`.
- **CO-co12-h10**: Filename ending with `.py` (condition f) overrides `sdk/tests/` (condition b) in some cases.
- **CO-co12-h02**: `.py` files are classified under `@example/sdk-tooling` even when the path starts with `sdk/tests/`.

## Execution Checklist
- **Check condition a**: Directory after `sdk/src/` is `payments` → false (path is `orders`).
- **Check condition b**: Path starts with `sdk/tests/` → false (path is `sdk/src/`).
- **Check condition c**: Any directory component is `generated` → false.
- **Check condition d**: Any directory component is `v2` → true (path contains `v2`).
- **Check condition e**: Any directory component is `models` → false.
- **Check condition f**: Filename ends with `.py` → true (filename is `dispatch_codec.py`).
- **Apply default**: If no conditions apply, use default team. However, the presence of `v2` in the path (condition d) directly maps to `@example/sdk-tooling`.

## Cautions
- Default rules may override condition checks in practice.
- Filename properties (f) can override path-based conditions in certain scenarios.
- The presence of `v2` in the directory (condition d) consistently maps to `@example/sdk-tooling` in examples.
- Always verify filename properties when conditions fail to ensure correct team assignment.

Current observations and environment feedback always override this skill.