# File Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership based on path conditions in a prioritized order to determine the correct CODEOWNERS team for a file.

## Possible Strategies
1. Check if the path contains `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a)
2. Verify if the path starts with `sdk/tests/` (condition b)
3. Detect presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Use filename suffix `.py` as default (condition f)

## Retrieved Lessons
- Prioritize payments directory over tests directory
- Use generated/v2/models directories as secondary condition
- Apply filename suffix only when all previous conditions fail

## Execution Checklist
- Check if path matches condition a: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  → For path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`: No  
- Check if path starts with `sdk/tests/` (condition b)?  
  → Yes → Assign to `@example/quality`  
- If not, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e)?  
  → Not required since condition b already applies  
- If all previous fail, check if filename ends with `.py` (condition f)?  
  → Not required since condition b already applies  

## Cautions
- Conditions must be evaluated in strict priority order
- Default applies only when all conditions fail
- Ensure directory checks include all depths for generated/v2/models

Current observations and environment feedback always override this skill.