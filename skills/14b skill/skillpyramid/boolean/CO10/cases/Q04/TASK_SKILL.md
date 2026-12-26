# Determine SDK Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team label for a file path in an SDK repository using CODEOWNERS policy rules, prioritizing immediate payments directory checks.

## Possible Strategies
1. Check for immediate payments directory after `sdk/src/` or `sdk/tests/`
2. If not payments, check for generated/v2/models directories at any depth
3. If not, check if file is Python and apply fallback rules

## Retrieved Lessons
- **check-immediate-payments-directory**: Primary check for payments directory immediately after `sdk/src/` or `sdk/tests/`
- **CO-co10-h10**: Secondary check for generated/v2/models patterns in test files
- **CO-co10-h16**: Priority to payments directory in test paths

## Execution Checklist
1. Split the path on `/` to identify directory components
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true, assign **@example/payments** immediately
3. If not, check if path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` (conditions b + c/d/e)
   - If true, assign **@example/quality**
4. If not, check if filename ends with `.py` (condition f)
   - If true, assign **@example/sdk-tooling**
5. Default to **@example/core** if none apply

## Cautions
- Always evaluate conditions in strict order: payments check → test/generated check → Python file check
- Never consider nested payments directories after initial check
- File extensions only matter for final fallback rule
- Generated/models directories only trigger if not under payments subdirectory

Current observations and environment feedback always override this skill.