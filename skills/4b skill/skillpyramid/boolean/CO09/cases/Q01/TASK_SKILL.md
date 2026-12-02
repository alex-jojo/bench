# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
1. Split the path into components.
2. Check if the path starts with `sdk/tests/` (condition b).
3. If not, check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
4. If condition a is true, assign `@example/payments`.
5. If condition a is false, check for `generated` (condition c), `v2` (condition d), or `models` (condition e) directories in any depth.
6. If none of the above, check if the filename ends with `.py` (condition f).
7. Use the first true condition, or default to `@example/core` if none apply.

## Retrieved Lessons
- **CO-co09-h13**: Assigns `@example/payments` to paths starting with `sdk/src/payments/`.
- **CO-co09-h20**: Assigns `@example/payments` to `sdk/src/payments/v2/generated/models/refund.py`.
- **path-based-team-assignment**: Evaluates conditions in strict priority order (b > a > c > d > e > f).
- **CO-co09-h18**: Prioritizes `payments` directory when path starts with `sdk/tests/`.
- **CO-co09-h07**: Uses prioritized directory and filename rules for team assignment.

## Execution Checklist
- **Split the path** into components (e.g., `sdk/src/payments/v2/generated/models/refund.ts` → `["sdk", "src", "payments", "v2", "generated", "models", "refund.ts"]`).
- **Check condition b**: Does the path start with `sdk/tests/`? No.
- **Check condition a**: Is the directory after `sdk/src/` or `sdk/tests/` exactly `payments`? Yes (`payments` is the second component).
- **Assign team**: `@example/payments` (condition a is true, no further checks needed).

## Cautions
- Ensure the path is split correctly and conditions are evaluated in order.
- Generated directories override all conditions except `sdk/tests/` when condition a is false.
- File extensions (e.g., `.py`) only override when condition a is false and no higher-priority conditions apply.
- Current observations and environment feedback always override this skill.