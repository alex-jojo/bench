# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path using directory and filename patterns, following condition priority.

## Possible Strategies
Evaluate the path against conditions a (payments directory), b (sdk/tests prefix), c (generated), d (v2), e (models), and f (filename) in order. Use the first applicable condition or default.

## Retrieved Lessons
- Condition a takes precedence over b, c, d, e, and f.
- "sdk/tests/payments/" satisfies condition a directly.
- "v2" and "models" directories are checked only if lower-priority conditions fail.

## Execution Checklist
1. Split path into components: ["sdk", "tests", "payments", "v2", "custom", "models", "refund.test.ts"]
2. Check condition a: "payments" directory after "sdk/tests/" → **True** → Team: @example/payments
3. Skip higher-priority conditions (b, c, d, e) as a is already satisfied.
4. Confirm filename ends with .ts (not .py) → irrelevant for this path.

## Cautions
- Condition order is critical: a > b > c > d > e > f.
- "generated", "v2", and "models" only override if lower-priority conditions fail.
- Default applies only when none of the conditions are met.