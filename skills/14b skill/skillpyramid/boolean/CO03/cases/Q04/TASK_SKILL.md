# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and c/d/e/f) to determine team ownership, with fallback to default.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritize evaluation of path patterns in ordered conditions.
- **ordered-path-team-assignment**: Use prioritized condition checks for team assignment.
- **CO-co03-h07**: Consider custom/models/v2 directories in path evaluation, noting that `.ts` files do not trigger condition f.
- **CO-co03-h18**: Presence of `models` directory maps to `@example/core` if `.py` condition is not met.

## Execution Checklist
1. **Check Condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - For `sdk/src/orders/v2/custom/models/dispatch.ts`: No, it is `orders`.

2. **Check Condition b**: Does the path start with `sdk/tests/`?  
   - No, it starts with `sdk/src/`.

3. **Check Conditions c/d/e + f**:  
   - Are any directory components `generated`, `v2`, or `models` **and** does the filename end with `.py`?  
     - Directories `v2` and `models` are present.  
     - Filename ends with `.ts`, not `.py`.  
     - Therefore, this condition is **not** met.

4. **Default Assignment**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order (a > b > c/d/e + f).
- The presence of `models` alone does not trigger `@example/sdk-tooling` without a `.py` file.
- Default to `@example/core` only when no other conditions are met.
- Verify filename extensions (e.g., `.ts` vs `.py`) affect condition f evaluation.

Current observations and environment feedback always override this skill.