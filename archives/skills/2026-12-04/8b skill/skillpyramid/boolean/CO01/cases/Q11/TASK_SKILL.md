# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in the SDK repository by applying prioritized path interpretation rules to select the appropriate team label.

## Possible Strategies
1. Parse the file path into components and evaluate against prioritized conditions
2. Check if the path matches condition a (payments directory) first
3. If not, check for presence of generated/v2/models directories (condition c/d/e)
4. If not, check if the path starts with sdk/tests/ (condition b)
5. Default to @example/core if none of the conditions apply

## Retrieved Lessons
- Priority order: payments directory > generated/v2/models directories > tests prefix
- Generated/v2/models directories override tests prefix in path evaluation
- Filename extensions are not part of the primary ownership determination

## Execution Checklist
- Split the path into components and identify the filename
- Check if the path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If not, check if any directory component is generated, v2, or models (condition c/d/e)
- If not, check if the path starts with sdk/tests/ (condition b)
- If none of the above, default to @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- Generated/v2/models directories override tests prefix in path evaluation
- Filename extensions are not part of the primary ownership determination
- Always verify against the full path components, not just immediate parent directories

Current observations and environment feedback always override this skill.