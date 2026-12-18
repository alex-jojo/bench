# File Ownership Determination  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Classify file ownership into one of four teams based on directory structure and filename patterns.  

## Possible Strategies  
1. Parse the file path into components using `/` as the delimiter.  
2. Check if the path matches **a** (payments directory directly after `sdk/src/` or `sdk/tests/`). If yes, assign to `@example/payments`.  
3. If **a** fails, check if the path starts with `sdk/tests/` (condition **b**). If yes, assign to `@example/quality`.  
4. If **b** fails, check if any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**). If yes, assign to `@example/sdk-tooling`.  
5. If all prior conditions fail, check if the filename ends with `.py` (condition **f**). If yes, assign to `@example/core`.  

## Retrieved Lessons  
- **file-ownership-rules**: Prioritize conditions in order (payments → tests → generated/v2/models → filename suffix).  
- **Path parsing**: Split the path into components and evaluate directory names at all depths.  
- **Filename check**: Only use `.py` suffix as a fallback when all other conditions are unmet.  

## Execution Checklist  
- Split the path into components (e.g., `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` → [`sdk`, `tests`, `orders`, `v2`, `custom`, `codecs`, `dispatch_codec.test.ts`]).  
- Check if the path starts with `sdk/tests/` → if yes, select `@example/quality`.  
- If not, check for `generated`, `v2`, or `models` in any directory component → if found, select `@example/sdk-tooling`.  
- If none of the above, check if the filename ends with `.py` → if yes, select `@example/core`.  

## Cautions  
- Conditions must be evaluated in strict priority order.  
- The `generated`, `v2`, or `models` directories can appear at any depth in the path.  
- The `.py` filename check is only used when all other conditions fail.  
- Do not override the priority order even if multiple conditions seem to apply.  

Current observations and environment feedback always override this skill.