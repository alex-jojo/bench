# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A reusable capability to evaluate file paths against predefined conditions to determine the correct team ownership.

## Possible Strategies
1. Split the path by '/' to identify components.
2. Check conditions in order: a (payments directory after sdk/src/ or sdk/tests/), b (path starts with sdk/tests/), c (directory contains 'generated'), d (directory contains 'v2'), e (directory contains 'models'), and f (filename ends with .py).
3. Apply the first matching condition; if none apply, use the default.

## Retrieved Lessons
- **path-based-team-assignment**: Evaluates path components against conditions a-f in strict order.
- **CO-co09-h09**: Delegates to shared path evaluation for SDK source files.
- **CO-co09-h05**: Uses versioned directories like v2 for team assignment.
- **CO-co09-h17**: Validates condition priority (a > b > c > d > e > f).
- **CO-co09-h06**: Handles 'generated' directories explicitly.

## Execution Checklist
1. Split the path into components: `["sdk", "src", "orders", "v1", "custom", "codecs", "dispatch_codec.ts"]`.
2. Check condition a: Directory after `sdk/src/` is "orders" (not "payments") → **false**.
3. Check condition b: Path does not start with `sdk/tests/` → **false**.
4. Check condition c: No directory component is "generated" → **false**.
5. Check condition d: No directory component is "v2" → **false**.
6. Check condition e: No directory component is "models" → **false**.
7. Check condition f: Filename ends with `.ts` (not `.py`) → **false**.
8. All conditions fail → Use default: `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a > b > c > d > e > f).
- "payments" directory must be immediately after `sdk/src/` or `sdk/tests/`.
- "generated", "v2", and "models" can occur at any depth.
- Filename extensions are secondary to directory structure.
- Default applies only when all conditions fail. Current observations and environment feedback always override this skill.