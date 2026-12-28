# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path based on predefined conditions and a default fallback.

## Possible Strategies
1. Split the file path into components and evaluate each condition in order.
2. Check for the presence of specific directories or filename patterns that trigger a team assignment.
3. Use the default team if no conditions are met.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order (a → b → c → d → e → default).
- **CO-co07-h15**: Delegates to path-team-determination for test paths under `sdk/tests/payments/`.
- **CO-co07-h16**: Uses path-team-determination for paths under `sdk/tests/payments/`.

## Execution Checklist
- Split the path into components: `["sdk", "src", "orders", "v1", "custom", "codecs", "dispatch_codec.ts"]`.
- Check if the directory after `sdk/src/` is `payments` → **No** (it's `orders`).
- Check if the path starts with `sdk/tests/` → **No** (it's `sdk/src/`).
- Check if any directory component is `generated` → **No**.
- Check if any directory component is `v2` → **No** (it's `v1`).
- Check if any directory component is `models` → **No** (it's `codecs`).
- Check if the filename ends with `.py` → **No** (it's `.ts`).
- Apply the default team: `@example/core`.

## Cautions
- Conditions must be evaluated in order (a → b → c → d → e → default).
- The default team is only used when none of the conditions are met.
- File extensions (e.g., `.ts`) do not influence team determination.
- Always verify against the exact path structure and conditions as defined in the task rules.