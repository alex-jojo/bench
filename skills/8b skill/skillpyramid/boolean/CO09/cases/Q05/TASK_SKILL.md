# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on directory structure and filename patterns.

## Possible Strategies
1. Check if the path matches condition a (payments directory immediately after sdk/src or sdk/tests)
2. If not, check condition b (path starts with sdk/tests)
3. If not, check if any directory component matches generated/v2/models
4. If none match, check if filename ends with .py

## Retrieved Lessons
- The payments team owns files in sdk/src/payments/ or sdk/tests/payments/ directories
- Quality team owns files in sdk/tests/ directories (but not payments subdirectories)
- SDK tooling owns files with generated/v2/models directories at any depth
- Core team owns .py files when no other conditions apply

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → if yes, select @example/payments
- If not, check if path starts with sdk/tests/ → if yes, select @example/quality
- If not, check for any directory component being generated/v2/models → if found, select @example/sdk-tooling
- If none of the above, check if filename ends with .py → if yes, select @example/core

## Cautions
- Conditions must be evaluated in strict order: a > b > (c/d/e) > f
- Paths under sdk/tests/payments/ always map to payments team
- .py files default to core team only if no other conditions apply

Current observations and environment feedback always override this skill.