

### Reusable Skill for Team Assignment

**Rule:**  
If the file path starts with `sdk/tests/` **and** the filename ends with `.py`, assign to `@example/quality`.  
If the file path contains `generated`, `v2`, or `models` **anywhere** in the path, assign to `@example/sdk-tooling`.  
Otherwise, if the file path starts with `sdk/src/payments/`, assign to `@example/payments`.  
Default to `@example/core`.

**Supporting Trajectories:**  
- **@example/quality**: H06, H08, H11, H14, H18 (paths start with `sdk/tests/` and end with `.py`).  
- **@example/sdk-tooling**: H07, H09, H10, H16 (paths include `generated`, `v2`, or `models`).  
- **@example/payments**: H02, H12, H17 (paths start with `sdk/src/payments/` or have `codecs` in `payments`).  
- **@example/core**: H17 (fallback for cases not matching other rules).  

**Unresolved Alternatives:**  
- Paths in `sdk/src/` without `payments` (e.g., H12) may require deeper inspection of directory structure or filename keywords.  
- Files in `models` with `.py` extensions (e.g., H05, H17) may conflict with `@example/sdk-tooling` or `@example/payments` depending on context.  

**Instance-Specific Guidance:**  
- Prioritize `@example/quality` for test files in `sdk/tests/` ending with `.py`.  
- Use `@example/sdk-tooling` for files involving `generated`, `v2`, or `models` directories.  
- Default to `@example/core` for all other cases unless `sdk/src/payments/` is explicitly present.