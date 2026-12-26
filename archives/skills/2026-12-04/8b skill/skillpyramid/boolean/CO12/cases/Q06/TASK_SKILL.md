# File Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership for a file path based on directory structure and filename patterns using prioritized conditions.

## Possible Strategies
1. Split the file path into components and identify the filename
2. Check if the path matches condition a (payments directory structure)
3. If not, check condition b (tests directory prefix)
4. If not, check for generated/v2/models directories (condition c/d/e)
5. If none match, use the default team

## Retrieved Lessons
- Use prioritized conditions: a > b > c/d/e
- Generated directories and versioning directories are treated as separate conditions
- Filename extensions only trigger condition f (`.py` files under `sdk/tests/`)

## Execution Checklist
- Split path into components: ["sdk", "src", "payments", "v1", "generated", "codecs", "refund_codec.ts"]
- Check condition a: Directory immediately after `sdk/src/` is exactly `payments` ✅
- Condition a is true, so stop evaluating other conditions
- Apply team: @example/payments

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e
- Filename extensions only trigger condition f (`.py` files under `sdk/tests/`)
- Generated directories (`generated`) and versioning directories (`v2`) are treated as separate conditions, not overlapping with `payments`

Current observations and environment feedback always override this skill.