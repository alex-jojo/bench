# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A reusable capability to evaluate file paths against predefined conditions to determine the correct team ownership.

## Possible Strategies
1. Split the file path into components.
2. Check conditions in order: a (payments), b (sdk/tests/), c (generated), d (v2), e (models).
3. Apply the first true condition. If none apply, use the default.

## Retrieved Lessons
- **path-based-team-assignment**: Evaluates conditions in strict order, prioritizing directory structure over filename.
- **CO-co09-h05**: Uses "v2" directories for SDK source files.
- **CO-co09-h17**: Delegates to shared path analysis for structured evaluation.

## Execution Checklist
- **Split path**: "sdk/src/orders/v2/custom/codecs/dispatch_codec.ts" → ["sdk", "src", "orders", "v2", "custom", "codecs", "dispatch_codec.ts"]
- **Check condition a**: "orders" ≠ "payments" → false
- **Check condition b**: Path does not start with "sdk/tests/" → false
- **Check condition c**: No "generated" directory → false
- **Check condition d**: "v2" directory present → true (first true condition)
- **Apply team label**: @example/sdk-tooling (based on "v2" directory in SDK source)

## Cautions
- Conditions must be evaluated in strict order (a > b > c > d > e > f).
- "v2" directories in SDK source files (e.g., "sdk/src/orders/v2/") map to @example/sdk-tooling.
- Filename extensions (.ts) are secondary to directory structure.
- Always verify environment feedback overrides this logic.

Current observations and environment feedback always override this skill.