

Based on the historical submissions and feedback, the following skill can be inferred:

**Skill:**  
When evaluating a file path, prioritize the following rules in order:  
1. **If the path starts with `sdk/tests/`**, the team is `@example/core`.  
2. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`**, the team is `@example/payments`.  
3. **If the path contains `generated`, `v2`, or `models` at any depth**, the team is `@example/sdk-tooling`.  
4. **If the filename ends with `.py`**, the team is `@example/quality`.  

**Unresolved Alternatives:**  
- The presence of `custom` in directory names (e.g., `sdk/src/orders/v2/custom/...`) may influence team assignment, but this is not explicitly covered by the rules.  
- Conflicts arise when paths satisfy multiple conditions (e.g., `sdk/src/payments/v2/custom/models/refund.py` satisfies both condition 2 and 3, but the correct label is `@example/quality`). This suggests that the priority order or additional context (e.g., file type) may override other rules.  

**Instance-Specific Guidance:**  
- Focus on the `sdk/tests/` prefix for `@example/core`.  
- Use `payments` directory in `sdk/src/` or `sdk/tests/` for `@example/payments`.  
- Check for `generated`, `v2`, or `models` in any directory for `@example/sdk-tooling`.  
- Default to `@example/quality` if no other conditions apply, especially for `.py` files.  

**Example Trajectory IDs:**  
- H05, H12, H16 (payments)  
- H07, H08, H15, H18, H19, H20 (core)  
- H14 (quality)  
- H09, H11 (conflicts requiring further analysis)