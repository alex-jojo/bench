# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## Possible Strategies
Evaluate path components in strict order: check for `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a), then check if the path starts with `sdk/tests/` (condition b), and finally check for `generated`, `v2`, or `models` directories (conditions c/d/e) combined with `.py` files (condition f). Assign based on the first matching condition.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritized evaluation of path patterns, emphasizing strict order of conditions (a > b > c/d/e).
- **ordered-path-team-assignment**: Condition-based team assignment workflow, confirming that `generated`, `v2`, or `models` combined with `.py` files map to `@example/sdk-tooling`.
- **CO-co03-h07**: Historical evidence of similar paths being assigned to `@example/quality`, but this appears to be outdated or conflicting with the current prioritized rules.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - If true, assign `@example/payments` immediately.  
   - For the path `sdk/src/orders/v2/generated/models/dispatch.py`, this is **false** (directory is `orders`).

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If true, proceed to evaluate for `generated`, `v2`, or `models` (conditions c/d/e) and `.py` (condition f).  
   - For the given path, this is **false** (starts with `sdk/src/`).

3. **Check conditions c/d/e and f**:  
   - Does the path contain `generated`, `v2`, or `models` at any depth **and** does the filename end with `.py`?  
     - For `sdk/src/orders/v2/generated/models/dispatch.py`, this is **true** (`v2`, `generated`, and `models` are present, and the file ends with `.py`).  
     - Assign `@example/sdk-tooling` as per the prioritized rules.

4. **Default**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order (a > b > c/d/e).  
- Avoid assuming filename extensions (`.py`) affect team assignment unless explicitly required by the current rules.  
- Verify that directory matches for `generated`, `v2`, or `models` are not nested under `payments` directories.  
- Historical examples (e.g., `CO-co03-h07`) may conflict with current rules; prioritize the explicitly stated conditions in the current task context.

Current observations and environment feedback always override this skill.