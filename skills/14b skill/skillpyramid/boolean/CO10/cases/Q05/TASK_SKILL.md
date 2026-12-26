# Determine SDK Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify SDK file paths into team ownership labels (@example/payments, @example/quality, @example/sdk-tooling, @example/core) using CODEOWNERS-style rules.

## Possible Strategies
1. Check for immediate `payments` directory under `sdk/src/` or `sdk/tests/`
2. If not, check for `models`, `generated`, or `v2` directories at any depth
3. Default to @example/core or @example/quality based on path structure

## Retrieved Lessons
- Immediate payments directory check takes precedence over all other conditions (check-immediate-payments-directory)
- Paths under `sdk/tests/` with `models` directory may indicate @example/quality ownership (CO-co10-h05)
- Payments directory priority in test paths overrides nested directories (CO-co10-h16)

## Execution Checklist
1. Split path on `/` to identify directory components
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true, assign @example/payments immediately
3. If not, check for:
   - `generated` (condition c)
   - `v2` (condition d)
   - `models` (condition e)
   - at any depth in the path
4. If any of c/d/e are present:
   - Assign @example/sdk-tooling
5. If none of the above:
   - Check if path starts with `sdk/tests/` (condition b)
   - If true, assign @example/quality
   - Else, default to @example/core

## Cautions
- Strictly follow evaluation order: condition a must be checked first
- Do not consider later `payments` directories after the immediate check
- Generated/v2/models directories can appear at any depth in the path
- File extensions (like .py) are not considered in team assignment

Current observations and environment feedback always override this skill.