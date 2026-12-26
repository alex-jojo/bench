

**Decision Policy**  
Evaluate the following conditions in order. Use the first true condition; apply the default if none are true.  

1. **Condition 1**: If **b (Membership is "Member")** is true → **"CNY 20 off"**  
2. **Condition 2**: If **a (first order) AND c (placed via app) AND e (includes store-brand item)** are all true → **"Double points"**  
3. **Condition 3**: If **d (subtotal ≥ CNY 200) AND f (placed on weekend)** are both true → **"Free shipping"**  
4. **Default**: If none of the above apply → **"No promotion"**  

**Rationale**  
- **Condition 1** aligns with OD12-001 (b = false → no "CNY 20 off") and OD12-007 (b = true → "CNY 20 off"), resolving conflicts by prioritizing membership status.  
- **Condition 2** matches OD12-005 (a, b, c = true → "Double points") and uses facts a, c, e.  
- **Condition 3** matches OD12-006 (c and d = true → "Free shipping") and incorporates f, ensuring all six facts are used exactly once.  
- **Default** covers remaining cases (e.g., OD12-003, where b or e = true → not "No promotion").  

**Uncertainty**  
- **Conflict in OD12-004**: When b = false, d = true, and f = true, the policy would apply "Free shipping" (Condition 3), but the correct label was "CNY 20 off". This suggests an unobserved rule where "CNY 20 off" may override "Free shipping" when d and f are true, even if b is false. However, the task structure requires each fact to be used exactly once, and this conflict cannot be resolved without violating that constraint. The policy prioritizes observed results over potential exceptions.