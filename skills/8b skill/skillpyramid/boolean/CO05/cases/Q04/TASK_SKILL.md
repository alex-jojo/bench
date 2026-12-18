# Codeowners Team Identification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct CODEOWNERS team for a file path based on directory structure and filename patterns.

## Possible Strategies
1. Split the file path into components
2. Check for the highest priority condition:
   - Condition a: Payments directory immediately after sdk/src or sdk/tests
   - Condition b: Path starts with sdk/tests
   - Condition c: Any occurrence of 'generated' directory
3. Apply the corresponding team based on the first true condition
4. Default to @example/sdk-tooling if no conditions match

## Retrieved Lessons
- Paths with 'payments' directory after 'sdk/tests/' (condition a) are owned by @example/payments
- Paths starting with 'sdk/tests/' (condition b) are owned by @example/quality
- Paths containing 'generated' directory (condition c) are owned by @example/core
- Condition a takes precedence over condition c when both are present

## Execution Checklist
- Split the path into components using '/' as delimiter
- Check if the directory immediately after 'sdk/src/' or 'sdk/tests/' is 'payments'
- If not, check if the path starts with 'sdk/tests/'
- If not, check for any occurrence of 'generated' directory at any depth
- If none of the conditions match, default to @example/sdk-tooling

## Cautions
- Always follow the condition priority order (a > b > c)
- The filename extension (.py) is not used for team determination
- Generated directories may conflict with other conditions
- Verify the directory structure carefully to avoid false positives

Current observations and environment feedback always override this skill.