# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on directory structure and file naming conventions.

## Possible Strategies
1. Check if path matches payments module condition (a)
2. Check if path is in tests directory (b)
3. Check for presence of generated/v2/models directories (c/d/e)
4. Use default if no conditions apply

## Retrieved Lessons
- Apply conditions in order with explicit precedence as defined in team-ownership-rules
- Prioritize directory structure analysis over filename extensions
- Treat models directory as a clear indicator for SDK tooling ownership

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If not, check if path starts with sdk/tests/ (condition b)
- If not, check for any directory components matching generated, v2, or models (condition c/d/e)
- If none match, use default team @example/core

## Cautions
- Assumes standard directory structure; may fail with unconventional path formats
- Explicitly prioritize condition order to avoid misclassification
- Verify that directory components are evaluated at any depth in the path

Current observations and environment feedback always override this skill.