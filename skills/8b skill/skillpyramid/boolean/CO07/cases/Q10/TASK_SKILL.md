# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership label to SDK files based on directory structure and filename patterns.

## Possible Strategies
1. Check if the path contains 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/'
2. Verify if the path starts with 'sdk/tests/'
3. Detect presence of 'generated', 'v2', or 'models' directories at any depth
4. Confirm filename ends with '.py' if needed

## Retrieved Lessons
- Prioritize 'payments' directory ownership over test paths and tooling directories
- Evaluate conditions in strict order: payments directory > tests prefix > tooling directories > default
- Avoid false positives from nested directories like 'generated/models'

## Execution Checklist
- Check if path starts with 'sdk/src/payments/' or 'sdk/tests/payments/' → if yes, select @example/payments
- If not, check if path starts with 'sdk/tests/' → if yes, select @example/quality
- If not, check for 'generated', 'v2', or 'models' directories at any depth → if found, select @example/sdk-tooling
- If none of the above, select @example/core as default

## Cautions
- Conditions must be evaluated in strict order
- Default to @example/core only when all other conditions fail
- Avoid false positives from nested directories like 'generated/models'

Current observations and environment feedback always override this skill.