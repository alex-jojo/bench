# Codeowners Path Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path structure using repository CODEOWNERS policy

## Possible Strategies
1. Check if path matches payments directory structure (highest priority)
2. Evaluate test paths that don't match payments pattern
3. Check for generated/v2/models directories
4. Verify Python files with .py extension

## Retrieved Lessons
- Payments paths (sdk/src/payments/ or sdk/tests/payments/) always map to @example/payments
- Test paths not matching payments pattern map to @example/quality
- Generated/v2/models directories require special evaluation
- Python files (.py) have specific ownership rules

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
  - If yes → return @example/payments
- If condition a not met, check if path starts with sdk/tests/ (condition b)
  - If yes → return @example/quality
- If neither a nor b apply, check for generated/v2/models directories (conditions c/d/e)
- If none apply, check if filename ends with .py (condition f)
- Default to @example/sdk-tooling if no conditions match

## Cautions
- Always evaluate condition a before other conditions
- Payments paths override test path evaluations
- Generated/v2/models directories require deeper analysis
- .py files may have special ownership rules
- Never assume directory structure; always verify path components

Current observations and environment feedback always override this skill.