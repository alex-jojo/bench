# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the conditions in order: a (payments directory), b (sdk/tests/ prefix), c (generated directory), d (v2 directory), e (models directory), and f (filename ends with .py). The first matching condition determines the team; otherwise, use the default.

## Retrieved Lessons
- **CO-co12-h03**: If the path contains a directory named `generated`, the team is `@example/sdk-tooling`.
- **CO-co12-h14**: If the path contains a `v2` directory, it may override the `payments` module.
- **CO-co12-h15**: The directory after `sdk/src/` being `payments` typically maps to `@example/payments`, but feedback may override this.

## Execution Checklist
1. **Check condition a**: The directory immediately after `sdk/src/` is `payments`.  
   - **True** for the path `sdk/src/payments/v1/generated/codecs/refund_codec.ts`.  
   - This would map to `@example/payments` by default.  

2. **Check condition c**: A directory component is `generated`.  
   - **True** (path includes `v1/generated`).  
   - However, condition a is checked first and is true, so this condition is not used.  

3. **Check condition d**: A directory component is `v2`.  
   - **False** (path contains `v1`).  

4. **Check condition e**: A directory component is `models`.  
   - **False** (path contains `codecs`).  

5. **Check condition f**: Filename ends with `.py`.  
   - **False** (filename ends with `.ts`).  

6. **Default**: If none of the conditions are met, use the default team.  
   - In this case, condition a is true, so the default is not applied.  

## Cautions
- Ensure conditions are evaluated in the specified order (a, b, c, d, e, f).  
- Verify that the path components match the exact criteria for each condition.  
- If the path meets multiple conditions, the first true condition in the order takes precedence.  
- Feedback may override default assumptions, as seen in some examples.  

Current observations and environment feedback always override this skill.