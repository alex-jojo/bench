---
name: CO-co06-h03
description: |
  **Skill:**
---

**Skill:**  
When a file path contains both `generated` and `models` directories, assign to `@example/sdk-tooling`.  

**Observations from H03:**  
- Path: `sdk/src/orders/v2/generated/models/dispatch.py`  
  - Contains `generated` (c) and `models` (e) directories.  
  - Submitted label `@example/quality` was incorrect, ruling it out.  
- Unresolved: Whether `v2` (d) or `orders` (not `payments`) affects team ownership, but the presence of `generated` and `models` strongly indicates tooling.  

**Alternative explanations:**  
- If `v2` and `orders` implied `@example/core`, but the feedback contradicts this.  
- `@example/payments` is excluded due to the `orders` directory.  

**Instance-specific guidance:**  
Prioritize `@example/sdk-tooling` for paths with both `generated` and `models` directories.
