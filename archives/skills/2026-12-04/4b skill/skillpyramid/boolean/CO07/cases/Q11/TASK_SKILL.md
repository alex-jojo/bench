# Determine File Owner by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Analyze the file path against conditions a-f in order. If none apply, use the default team. Conditions are evaluated in sequence, with the first true condition determining the team. If no conditions are met, the default team is used.

## Retrieved Lessons
- **Condition c (generated)**: Paths containing "generated" may map to `@example/payments` or `@example/core` based on context.
- **Condition b (sdk/tests)**: Paths starting with `sdk/tests/` map to `@example/quality`.
- **Condition a (payments after sdk/src or tests)**: Paths with "payments" immediately after `sdk/src/` or `sdk/tests/` map to `@example/payments`.
- **Condition d (v2)**: Paths containing "v2" may override other conditions if applicable.
- **Condition f (ends with .py)**: Files ending in `.py` map to `@example/quality` if no other conditions apply.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` → No (`orders` is the directory after `sdk/src/`).
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Path starts with `sdk/src/` → No.
3. **Check condition c**: Does the path contain a directory component `generated`?  
   - Path components: `sdk`, `src`, `orders`, `v1`, `custom`, `codecs` → No.
4. **Check condition d**: Does the path contain a directory component `v2`?  
   - Path contains `v1` → No.
5. **Check condition e**: Does the path contain a directory component `models`?  
   - Path components: `sdk`, `src`, `orders`, `v1`, `custom`, `codecs` → No.
6. **Check condition f**: Does the filename end with `.py`?  
   - Filename: `dispatch_codec.ts` → No.
7. **Default**: No conditions are met → Use default team.

## Cautions
- Conditions are evaluated in strict order. If multiple conditions could apply, the first true condition takes precedence.
- The default team (`@example/core`) is used when no conditions are met, but repository-specific rules may override this.
- Ensure the path is parsed correctly, as directory components may appear at any depth.
- The filename's extension (`.ts` in this case) does not trigger condition f, so it is ignored in this scenario.

Current observations and environment feedback always override this skill.