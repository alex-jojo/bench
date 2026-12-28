# Determine Code Owner from File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team that owns a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against a set of prioritized conditions to determine the owning team. Conditions check for specific directory structures and file types, with the first matching condition dictating the team.

## Retrieved Lessons
- **Condition a** takes precedence: If the path starts with `sdk/src/payments/`, the team is `@example/payments`.
- **Generated directories** (e.g., `generated`) do not override condition a if it is already satisfied.
- **Condition b** (path starts with `sdk/tests/`) is only relevant if condition a is not met.
- **Conditions c, d, e** (directories like `generated`, `v2`, `models`) are evaluated only if earlier conditions (a, b) are false.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/`?  
   - If yes, assign to `@example/payments`.  
   - If no, proceed to condition b.  

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If yes, assign to `@example/quality`.  
   - If no, proceed to conditions c, d, e.  

3. **Check condition c**: Does the path contain a `generated` directory?  
   - If yes, assign to `@example/sdk-tooling`.  
   - If no, proceed to condition d.  

4. **Check condition d**: Does the path contain a `v2` directory?  
   - If yes, assign to `@example/core`.  
   - If no, proceed to condition e.  

5. **Check condition e**: Does the path contain a `models` directory?  
   - If yes, assign to `@example/core`.  
   - If no, use the default (`@example/core`).  

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e).  
- File extensions (e.g., `.py`, `.ts`) do not override directory-based conditions unless explicitly stated.  
- If the path contains multiple matching conditions, the first one in the order above takes precedence.  
- The default team (`@example/core`) is used only when none of the conditions are met.  

Current observations and environment feedback always override this skill.