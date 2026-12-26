# Determine SDK Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories (@example/payments, @example/quality, @example/sdk-tooling, @example/core) based on directory structure and prioritized conditions.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (highest priority)
2. If not, check if path starts with `sdk/tests/` and contains generated/v2/models
3. If not, check for presence of generated/v2/models directories at any depth
4. Default to @example/core if none apply

## Retrieved Lessons
- Immediate payments directory check takes precedence over all other conditions (from check-immediate-payments-directory)
- Test files with generated/v2/models directories default to @example/quality unless payments directory is present (from CO-co10-h10)
- Generated/models directories in non-payments paths trigger @example/sdk-tooling (from CO-co10-h02)

## Execution Checklist
1. Split path on `/` to identify directory components
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`:
   - If true, assign **@example/payments**
   - Ignore deeper directories and file extensions
3. If not, check if path starts with `sdk/tests/`:
   - If true, check for generated/v2/models directories at any depth
   - If found, assign **@example/quality**
4. If not, check for generated/v2/models directories at any depth:
   - If found, assign **@example/sdk-tooling**
5. If none apply, default to **@example/core**

## Cautions
- Always evaluate conditions in strict order (a > b > c/d/e)
- Never use filename patterns except for .py check
- Handle directory matches at any depth for generated/models/v2
- Payments directory check overrides all other conditions when applicable

Current observations and environment feedback always override this skill.