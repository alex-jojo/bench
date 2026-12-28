# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file based on its path structure using predefined conditions.

## Possible Strategies
1. Split the file path into components.
2. Check if the path satisfies condition a (payments directory after sdk/src/).
3. If not, check condition b (path starts with sdk/tests/).
4. If not, check for any of c (generated), d (v2), or e (models) directories at any depth.
5. If none apply, use the default (filename ends with .py).

## Retrieved Lessons
- **path-based-team-assignment**: Evaluate path components against conditions in strict order.
- **CO-co09-h16**: Prioritize "payments" directory immediately after "sdk/src/".
- **CO-co09-h19**: Handle "v2" or "models" directories as secondary checks.

## Execution Checklist
- Split the path into components: `["sdk", "src", "payments", "v2", "generated", "models", "refund.ts"]`
- Check condition a: "payments" is immediately after "sdk/src/" → **True**
- Apply team ownership: `@example/payments`

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e > default).
- Ignore later directory names like "payments" when determining module.
- Filename extensions are secondary to directory structure.
- If multiple conditions apply, use the first true condition in order.