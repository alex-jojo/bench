

**Skill:**  
Evaluate the three conditions in this order:  
1. **If `a` (first order) is true → "Double points"**  
2. **Else, if `b` AND `c` (member and app) are true → "CNY 20 off"**  
3. **Else, if `d` OR `e` OR `f` (subtotal ≥200, store-brand, or weekend) is true → "Free shipping"**  
Default: **"No promotion"**  

**Instance-Specific Guidance:**  
- **Condition 1 (`a`)** takes priority, overriding other conditions (e.g., `b`, `c`, `d`, `e`, `f`).  
- **Condition 2 (`b AND c`)** applies only if `a` is false.  
- **Condition 3 (`d OR e OR f`)** applies if both `a` and `b AND c` are false.  
- **Unresolved Alternatives:**  
  - If `d` is true but not the first condition (e.g., `a` is true), "Double points" overrides "CNY 20 off" or "Free shipping".  
  - If `e` or `f` are true but not the first condition, they may still trigger "Free shipping" if `a` and `b AND c` are false.  
  - Conflicts in condition order (e.g., `d` vs. `b AND c`) require explicit priority rules, which are not fully resolved in all scenarios.  

**Label Conclusion:**  
The promotion is determined by the first true condition in the specified order. If all conditions fail, "No promotion" applies.