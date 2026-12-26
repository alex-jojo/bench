# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team label for a file path based on the repository's CODEOWNERS policy, applying ordered conditions to determine ownership.

## Possible Strategies
1. Check if the path satisfies condition a (payments directory after sdk/src or tests) 
2. Check if path starts with sdk/tests (condition b) 
3. Check for generated, v2, or models directories (conditions c, d, e) 
4. Default to .py files (condition f)

## Retrieved Lessons
- CO-co02-h07: Payments directory handling (condition a takes precedence)
- CO-co02-h17: v2/custom/models path handling (not applicable for v1 paths)
- payments-core-logic: Core module determination logic (applies when condition a is true)

## Execution Checklist
- Check if the path is under sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If condition a is true, return @example/payments
- If condition a is false, check if path starts with sdk/tests (condition b)
- If condition b is true, return @example/core
- If condition b is false, check for generated, v2, or models directories (conditions c, d, e)
- If any of these conditions are true, return the corresponding team:
  - generated → @example/sdk-tooling
  - v2 → @example/core
  - models → @example/core
- If none of the conditions are met, return @example/core if the filename ends with .py (condition f)

## Cautions
- Ensure path analysis follows the exact condition order and prioritization as defined in the repository's CODEOWNERS policy
- Do not apply condition f unless all previous conditions are false
- For paths under sdk/src/payments/, condition a always takes precedence
- For paths with v2 or models directories, check condition a first before applying other rules