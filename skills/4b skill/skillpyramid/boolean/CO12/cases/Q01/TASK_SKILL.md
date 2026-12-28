# Code Owners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the conditions in order (a, b, c) and apply the first matching rule. If none apply, use the default team.

## Retrieved Lessons
- **CO-co12-h07**: Condition a (payments directory) takes precedence over condition b (sdk/tests/).
- **CO-co12-h18**: If the path starts with `sdk/tests/payments/`, the team is `@example/payments` regardless of deeper directories.
- **CO-co12-h09**: Condition a is evaluated first, and other conditions (c, d, e) do not override it.

## Execution Checklist
1. Split the path into components and check if the directory immediately after `sdk/tests/` is `payments` (condition a).  
   - Path: `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts`  
   - Directory after `sdk/tests/`: `payments` → **Condition a is true**.  
2. Since condition a is true, apply `@example/payments` as the team.  
   - No other conditions (b, c, d, e) override condition a.  
3. Verify that the filename does not end with `.py` (condition f is irrelevant here).  

## Cautions
- Always evaluate conditions in strict order (a → b → c).  
- Check directory components at all depths, not just immediate parents.  
- The default team (`@example/core`) is only used if none of the conditions are met.  

Current observations and environment feedback always override this skill.