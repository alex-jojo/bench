---
name: CO-co09-h05
description: |
  **Skill:**
---

**Skill:**  
If a file path contains `v2` at any depth (e.g., `orders/v2/...`), it maps to `@example/sdk-tooling`, not `@example/payments`. The presence of `v2` overrides the `payments` module check (condition a) because `v2` satisfies condition 3 (c, d, or e).  

**Observations from H05:**  
- Path: `sdk/src/orders/v2/...` → `v2` is present (satisfies **d**).  
- Condition a (payments module) is false (directory after `sdk/src/` is `orders`, not `payments`).  
- Condition b (starts with `sdk/tests/`) is false.  
- Condition 3 (contains `v2`) is true → label `@example/sdk-tooling` (not `@example/payments`).  

**Unresolved Alternatives:**  
- If `v2` were not present, the default label (`@example/core`) might apply, but this case explicitly triggers condition 3.  
- No evidence rules out `@example/quality` here, but `sdk/tests/` is not in the path.  

**Future Guidance:**  
Prioritize `v2`, `generated`, or `models` in any depth over module-specific checks (a, b). Use `@example/sdk-tooling` for paths with these markers.
