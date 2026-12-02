# File Team Assignment Based on Path Patterns

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. Check if the path matches condition a (payments directory after sdk/src or sdk/tests)
2. If not, check for generated/v2/models directories (condition c/d/e)
3. If not, check if path starts with sdk/tests/ (condition b)
4. Default to @example/core if none match

## Retrieved Lessons
- Prioritize condition a over other conditions when paths include payments directory
- Generated/v2/models directories map to @example/core unless overridden by higher-priority conditions
- SDK tests paths follow specific ownership rules regardless of file extensions

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → assign @example/payments
- If not, check for any directory component being generated/v2/models → assign @example/core
- If not, check if path starts with sdk/tests/ → assign @example/quality
- If none match, default to @example/core

## Cautions
- Conditions are evaluated in strict order: a → c/d/e → b → default
- The presence of generated/v2/models in any directory level triggers @example/core unless overridden
- Payments directory takes precedence over all other conditions when applicable

Current observations and environment feedback always override this skill.