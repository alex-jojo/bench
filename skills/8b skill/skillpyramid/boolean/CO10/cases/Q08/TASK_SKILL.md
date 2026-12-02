# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on path patterns using prioritized condition evaluation. Maps paths to teams via CODEOWNERS policy rules.

## Possible Strategies
1. Check if path matches condition a (payments directory in sdk/src or sdk/tests)
2. If not, check condition b (path starts with sdk/tests/)
3. If not, check for generated/v2/models directories (conditions c/d/e)
4. If none apply, use default condition f (.py files) or fallback to @example/core

## Retrieved Lessons
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` directly map to @example/payments (CO-co10-h08)
- Condition a takes precedence over other conditions (CO-co10-h07)
- Generated/v2/models directories only override if higher conditions fail (CO-co10-h04)
- .py files default to @example/sdk-tooling if no higher conditions apply (co-co10-h14)

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments
- If not, check if path starts with `sdk/tests/` → if yes, select @example/quality
- If not, check for any directory named generated/v2/models at any depth → if found, select @example/sdk-tooling
- If not, check if filename ends with .py → if yes, select @example/sdk-tooling
- If none match, default to @example/core

## Cautions
- Condition a (payments directory) always overrides other conditions
- Generated/v2/models directories only apply when higher conditions fail
- .py files only apply when no directory conditions are met
- Do not apply multiple conditions simultaneously - use strict priority order

Current observations and environment feedback always override this skill.