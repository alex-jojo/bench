---
name: OD-od03-h10
description: |
  **Skill:**
---

**Skill:**  
If an order includes a store-brand item **and** was placed on a weekend (Saturday/Sunday), the promotion is **"Free shipping"**.  

**Observations:**  
- Trajectory H10 confirms that `e` (store-brand item) and `f` (Saturday) are both true.  
- The submitted label "No promotion" was incorrect, ruling out the default.  
- Since `a`, `b`, `c`, and `d` are false, the only active facts are `e` and `f`, which must trigger one of the three conditions.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., whether `e AND f` → "Free shipping" or another label) is inferred from feedback.  
- Other combinations (e.g., `e OR f`, `e AND d`) are not confirmed but ruled out by the input data.  

**Instance-Specific Guidance:**  
For future cases with `e` and `f` true, apply **"Free shipping"** unless contradicted by other facts.
