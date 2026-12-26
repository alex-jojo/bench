# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Check if path matches condition a (payments directory structure)
2. Check if path matches condition b (tests directory)
3. Check if path contains generated/v2/models directories
4. Default to condition f (filename ends with .py)

## Retrieved Lessons
- Use ordered path conditions (a → b → c/d/e → f) for team mapping
- Prioritize condition a for paths starting with sdk/tests/payments/
- Treat generated, v2, and models directories as equal priority for sdk-tooling
- Default to core for Python files (.py extensions)

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If not, check if path starts with sdk/tests/ (condition b)
- If not, check for presence of generated/v2/models directories (condition c/d/e)
- If none match, check if filename ends with .py (condition f)

## Cautions
- Assumes standard directory structure; may fail with non-conventional path layouts
- Conditions are evaluated in strict order (a → b → c/d/e → f)
- Overrides only occur when higher-priority conditions are met
- No directory or file name assumptions beyond explicit patterns

Current observations and environment feedback always override this skill.