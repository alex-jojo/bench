# Determine SDK Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team label for a file path in an SDK repository based on directory structure, file type, and CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate payments directory)
2. If not, check for `generated`, `v2`, or `models` directories at any depth combined with `.py` file extension
3. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- **check-immediate-payments-directory**: Priority check for payments directory immediately after `sdk/src/` or `sdk/tests/` takes precedence over all other conditions
- **CO-co10-h17**: After confirming payments directory is not present, check for generated Python files to assign to `@example/sdk-tooling`
- **CO-co10-h10**: If payments directory is not present, check for test files with generated/v2/models directories to assign to `@example/quality`

## Execution Checklist
1. Split the file path on `/` to identify directory components
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`:
   - If true, assign **@example/payments**
   - Skip all other checks
3. If not, check if the path contains `generated`, `v2`, or `models` at any depth **and** ends with `.py`:
   - If true, assign **@example/sdk-tooling**
4. If not, check if the path starts with `sdk/tests/`:
   - If true, assign **@example/quality**
5. If none of the above apply, default to **@example/core**

## Cautions
- Always evaluate conditions in strict order: payments directory check first, then generated/v2/models + .py, then test paths
- The filename's business purpose is irrelevant
- Directories named `generated`, `v2`, or `models` at any depth may affect outcome
- File extensions (like `.py`) only matter when combined with generated/v2/models directories
- Do not consider nested `payments` directories beyond the immediate one after `sdk/src/` or `sdk/tests/`

Current observations and environment feedback always override this skill.