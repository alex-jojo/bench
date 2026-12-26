---
name: CO-co12-h15
description: |
  **Skill:**
---

**Skill:**  
If the file path contains any of the directories `generated`, `v2`, or `models` **and** the filename does **not** end with `.py`, assign `@example/quality`. This overrides other conditions like `sdk/src/payments` unless the path excludes all three directories (`generated`, `v2`, `models`).  

**Evidence:**  
- **H15** confirms that a path with `v2` and `models` (conditions `d` and `e`) and a `.ts` file (not `f`) maps to `@example/quality`.  
- The presence of `a` (sdk/src/payments) does not override this rule in this case, suggesting that `c`, `d`, or `e` take precedence when combined with `¬f`.  

**Unresolved Alternatives:**  
- Could `a` (sdk/src/payments) alone map to `@example/payments` if `c`, `d`, and `e` are absent?  
- Does `f` (`.py` files) always map to `@example/sdk-tooling` regardless of other conditions?  

**Future Guidance:**  
Prioritize checking for `c`, `d`, or `e` **and** `¬f` first. If met, assign `@example/quality`. Otherwise, evaluate `a` or `f` for other labels.
