# Path-to-Team Mapping Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file ownership to one of four teams (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on hierarchical directory analysis and prioritized conditions.

## Possible Strategies
1. **Check Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`.
3. **Check Conditions c/d/e/f**: If any directory component is `generated`, `v2`, or `models` (at any depth), or if the file ends with `.py`, assign `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign `@example/core`.

## Retrieved Lessons
- **path-to-team-mapping-logic**: Conditions must be evaluated in strict order (`a` > `b` > `c/d/e/f`). Deeper directory components or file extensions do not override higher-priority conditions.
- **CO-co02-h03**: Files in `sdk/tests/` with `generated` directories map to `@example/payments` due to condition `a` taking precedence over `b`.
- **CO-co02-h04**: Paths with `generated`, `v2`, or `models` directories (conditions c/d/e) override other conditions and map to `@example/sdk-tooling`.
- **CO-co02-h17**: Paths with `v2` and `models` directories may map to `@example/core` if `payments` is not the immediate child of `sdk/src/`.
- **CO-co02-h05**: Paths with `v2`, `models`, and `.py` may map to `@example/payments` in specific cases, but this conflicts with the strict evaluation order.

## Execution Checklist
1. **Evaluate Condition a**:
   - Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.
   - If true, assign `@example/payments` and stop further checks.

2. **Evaluate Condition b**:
   - Check if the path starts with `sdk/tests/`.
   - If true, assign `@example/quality` and stop further checks.

3. **Evaluate Conditions c/d/e/f**:
   - Check if any directory component is `generated`, `v2`, or `models` (at any depth).
   - Check if the filename ends with `.py`.
   - If any of these are true, assign `@example/sdk-tooling` and stop further checks.

4. **Default Assignment**:
   - If none of the above conditions apply, assign `@example/core`.

## Cautions
- **Strict Evaluation Order**: Conditions must be evaluated in the order `a` > `b` > `c/d/e/f`. Higher-priority conditions override lower ones.
- **Avoid Assumptions**: Do not assume mappings not explicitly defined by the rules (e.g., `v2` alone may not always map to `@example/payments`).
- **Filename Extension Check**: Ensure the filename ends with `.py` for condition `f` to be satisfied.
- **Directory Depth**: Conditions c, d, and e apply to any directory depth, not just the immediate parent.

Current observations and environment feedback always override this skill.