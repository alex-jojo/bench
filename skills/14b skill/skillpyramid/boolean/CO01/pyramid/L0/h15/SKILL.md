---
name: CO-co01-h15
description: |
  **Provisional Skill for Path-Based Team Assignment**
---

**Provisional Skill for Path-Based Team Assignment**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a), assign `@example/core`. This is supported by trajectory H15, where `sdk/src/payments/...` correctly mapped to `@example/core`.  

Other conditions:  
- If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.  
- If any directory component is `generated`, `v2`, or `models` (conditions c, d, e), assign `@example/sdk-tooling`.  
- Default to `@example/payments` if none of the above apply.  

**Unresolved Alternatives**:  
- The mapping of `condition a` to `@example/core` contradicts the intuitive expectation of `@example/payments`. This may reflect a specific organizational structure not captured by the rules.  
- No evidence yet confirms or refutes whether `@example/sdk-tooling` applies to paths with `models` (e.g., `sdk/src/payments/models/...`).  

**Instance-Specific Guidance**:  
Prioritize `condition a` (payments directory) for `@example/core`, even if it seems counterintuitive. Use the other conditions in order unless new feedback contradicts this pattern.
