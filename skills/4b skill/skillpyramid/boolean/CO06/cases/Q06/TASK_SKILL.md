# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign teams to file paths based on directory and filename patterns using a reusable evaluation skill.

## Possible Strategies
Evaluate the file path against conditions a, b, c, d, e, f in order. Use the first matching condition to determine the team. If none match, use the default.

## Retrieved Lessons
- CO-co06-h13: Path-based conditions (sdk/tests/, generated, v2, models)
- CO-co06-h15: Path evaluation logic (directory and filename checks)
- CO-co06-h01: Team assignment logic (priority-based condition checking)

## Execution Checklist
1. Split the file path into components: `sdk/tests/orders/v1/custom/models/dispatch.test.ts`
2. Check if the path starts with `sdk/tests/` (condition b): ✅ Met
3. If condition b is met, assign team: `@example/quality`
4. Verify no higher-priority conditions (a, c, d, e, f) are met:
   - Condition a: `sdk/src/payments/` or `sdk/tests/payments/` → ❌ Not met
   - Condition c: `generated` directory → ❌ Not present
   - Condition d: `v2` directory → ❌ Not present
   - Condition e: `models` directory → ✅ Met (but condition b takes precedence)
   - Condition f: `.py` filename → ❌ Not applicable
5. Since condition b is the first true condition, use `@example/quality`

## Cautions
- Conditions are evaluated in order of priority (a → b → c → d → e → f)
- `generated`, `v2`, and `models` directories override lower-priority conditions when present
- The default applies only when no conditions are met
- Always verify the path structure against the exact rules for each condition

Current observations and environment feedback always override this skill.