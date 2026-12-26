# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Parse the file path into directory components
2. Check for payments module (a) - paths starting with sdk/src/payments/ or sdk/tests/payments/
3. Check for tests directory (b) - paths starting with sdk/tests/
4. Check for generated/v2/models directories (c/d/e) - any occurrence of these directories at any depth
5. Default to core team (f) - files ending with .py

## Retrieved Lessons
- sdk-team-ownership-rules: Implements ordered condition evaluation for path-based ownership determination using strict priority rules

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (assign @example/payments)
- Check if path starts with sdk/tests/ (assign @example/quality)
- Check if path contains generated/v2/models directories at any depth (assign @example/sdk-tooling)
- If none of the above, check if filename ends with .py (assign @example/core)

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e → f)
- The presence of v2 directory in the path (sdk/src/orders/v2/...) triggers sdk-tooling ownership
- No directory or file name assumptions beyond explicit patterns in the CODEOWNERS policy

Current observations and environment feedback always override this skill.