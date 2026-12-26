

To determine the correct team for a given file path, we apply a structured evaluation of the path based on the following conditions, in order of priority:

1. **Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`**. If true, the team is `@example/payments`.  
2. **Check if the path starts with `sdk/tests/`**. If true, the team is `@example/quality`.  
3. **Check if any of the directories in the path contain `generated`, `v2`, or `models`**. If true, the team is `@example/core`.  
4. **If none of the above conditions are met**, the team is determined by the filename:  
   - If the filename ends with `.py`, the team is `@example/core`.  
   - Otherwise, the team is `@example/sdk-tooling`.

---

### Skill Induction

**Skill:**  
To determine the correct team for a file path in the repository:  
- Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → assign `@example/payments`.  
- If the path starts with `sdk/tests/` → assign `@example/quality`.  
- If the path contains `generated`, `v2`, or `models` in any directory → assign `@example/core`.  
- If none of the above, check the filename:  
  - If it ends with `.py` → assign `@example/core`.  
  - Else → assign `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- The condition for `@example/quality` (path starting with `sdk/tests/`) may sometimes conflict with other conditions (e.g., paths in `sdk/tests/payments/`).  
- The default rule based on filename (`.py` → `core`) is not always consistent with the correct labels in all cases, but it aligns with most examples.  

**Instance-Specific Guidance:**  
- Paths in `sdk/src/payments/` or `sdk/tests/payments/` are typically assigned to `@example/payments` unless other conditions override it.  
- Paths with `generated`, `v2`, or `models` are generally assigned to `@example/core`, but exceptions exist (e.g., `sdk/tests/payments/` with `generated`).  
- The default rule based on `.py` filenames is reliable but may need adjustment for specific cases where the correct label is not `core`.