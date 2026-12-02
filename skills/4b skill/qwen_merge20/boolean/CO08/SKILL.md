

**Skill:**  
If the file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`.  
If the path starts with `sdk/tests/` and does not meet the above, the team is `@example/quality`.  
If the path contains a directory component `generated`, the team is `@example/sdk-tooling`.  
If the path contains a directory component `v2`, the team is `@example/core`.  
If the path contains a directory component `models`, the team is `@example/quality`.  
If none of the above conditions are met, the default team is `@example/core`.  

**Unresolved Alternatives:**  
- The priority of `models` (e) over `payments` (a) is ambiguous in some cases, as seen in H06 and H14.  
- The presence of `v2` (d) or `generated` (c) may conflict with `payments` (a) or `tests` (b) in certain paths.  
- The filename extension (e.g., `.py` vs. `.ts`) does not directly influence team assignment, but some examples suggest it may be considered in edge cases.  

**Instance-Specific Guidance:**  
- Always prioritize `payments` (a) when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
- If `models` (e) is present in the directory structure, it may override `payments` (a) or `tests` (b) depending on the context.  
- The team for `generated` (c) is `@example/sdk-tooling`, while `v2` (d) maps to `@example/core`.  
- The default team (`@example/core`) applies when none of the conditions are met, but exceptions like `@example/quality` may exist based on unaccounted factors.