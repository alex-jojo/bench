

**Decision Policy:**  
1. **If `e AND d` (store-brand item and subtotal ≥ CNY 200) → "CNY 20 off"**  
2. **Else if `f` (weekend) → "Free shipping"**  
3. **Else if `a OR b OR c` (first-time, member, or app order) → "Double points"**  
4. **Else → "No promotion"**  

**Label Assignments:**  
- Condition 1: "CNY 20 off"  
- Condition 2: "Free shipping"  
- Condition 3: "Double points"  
- Default: "No promotion"  

**Rationale:**  
- **Condition 1** aligns with confirmed cases (e.g., OD05-005) where "CNY 20 off" requires both `e` and `d`.  
- **Condition 2** matches "Free shipping" on weekends (OD05-007) when `e` is false.  
- **Condition 3** prioritizes `a`, `b`, or `c` for "Double points" (OD05-006), resolving conflicts where `b` or `c` override other conditions.  
- The **default** handles unobserved cases (e.g., OD05-008).  

**Uncertainty:**  
- The interaction between `a`, `b`, and `c` in Condition 3 may have edge cases (e.g., non-members using the app).  
- No explicit examples confirm "Free shipping" without `d`, but the rule prioritizes `f` over `d` as per feedback.