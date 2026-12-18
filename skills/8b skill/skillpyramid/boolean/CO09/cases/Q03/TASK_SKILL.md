# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by applying prioritized path interpretation rules to map paths to CODEOWNERS teams.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if the path matches condition a (payments directory)
3. If not, check condition b (tests prefix)
4. If not, check conditions c/d/e (generated/v2/models directories)
5. Default to condition f (.py files) if no other conditions match

## Retrieved Lessons
- sdk-team-ownership-rules: Paths under `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories
- Priority order: a > b > (c/d/e) > f
- `.test.ts` files use the same logic as `.py` files but follow the same condition priority

## Execution Checklist
- Split path into components: ["sdk", "tests", "payments", "v1", "generated", "codecs", "refund_codec.test.ts"]
- Check condition a: Path starts with `sdk/tests/payments/` → TRUE
- Apply team: @example/payments (condition a takes priority over other conditions)

## Cautions
- Paths with `generated` directories still follow the same condition priority
- `.test.ts` files use the same logic as `.py` files but are not classified under `@example/core`
- Always verify condition priority order (a > b > c/d/e > f)

Current observations and environment feedback always override this skill.