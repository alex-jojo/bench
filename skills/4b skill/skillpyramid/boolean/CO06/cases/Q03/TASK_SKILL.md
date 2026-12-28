# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for file paths using path-based conditions and delegate to core logic.

## Possible Strategies
Evaluate the file path against conditions a-f in order. Use the first matching condition; default to core if none match.

## Retrieved Lessons
- **CO-co06-h13**: Path-based conditions (sdk/src/payments, sdk/tests, generated, v2, models).
- **CO-co06-h15**: Reusable path-evaluation logic.
- **CO-co06-h01**: Delegation to team-assignment-by-path skill.

## Execution Checklist
1. Split the path into components: `sdk/src/orders/v1/custom/models/dispatch.ts`.
2. Check for condition a: Directory after `sdk/src/` is `orders` (not `payments`) → **false**.
3. Check for condition b: Path starts with `sdk/tests/` → **false**.
4. Check for condition c: Directory component `generated` → **false**.
5. Check for condition d: Directory component `v2` → **false**.
6. Check for condition e: Directory component `models` → **true** (path includes `models`).

## Cautions
- Conditions are evaluated in strict order.
- `models` directory overrides lower-priority conditions.
- Default applies only when no conditions are met.

Current observations and environment feedback always override this skill.