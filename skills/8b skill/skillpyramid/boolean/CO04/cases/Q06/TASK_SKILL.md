# Codeowners Team Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path patterns against prioritized conditions to select the correct team ownership from [@example/payments, @example/quality, @example/sdk-tooling, @example/core]

## Possible Strategies
1. Check if path matches condition **a** (payments directory immediately after sdk/src/ or sdk/tests/)
2. If not, check condition **b** (path starts with sdk/tests/)
3. If not, check for generated/v2/models directories (conditions c/d/e)
4. Default to core team if no conditions match

## Retrieved Lessons
- Paths matching **a** (payments directory) always override other conditions (CO-co04-h13, CO-co04-h15)
- **a** takes precedence even when other conditions like **b** are also met (CO-co04-h09)
- sdk/src/payments/ paths are explicitly assigned to payments team (CO-co04-h20)
- Generated directories (condition c) only apply when **a** is false (CO-co04-h07)

## Execution Checklist
- Split path into components and identify filename
- Check if directory immediately after sdk/src/ or sdk/tests/ is exactly payments (condition a)
- If condition a is true, assign to @example/payments
- If condition a is false, check if path starts with sdk/tests/ (condition b)
- If condition b is true, assign to @example/quality
- If neither a nor b are true, check for generated/v2/models directories (conditions c/d/e)
- If none of the above, default to @example/core

## Cautions
- Condition a must be evaluated before any other conditions
- Generated/v2/models directories only apply when a/b are false
- Filename extension (condition f) is irrelevant for team assignment
- The example path satisfies condition a (payments directory) and should be assigned to @example/payments despite containing generated directory

Current observations and environment feedback always override this skill.