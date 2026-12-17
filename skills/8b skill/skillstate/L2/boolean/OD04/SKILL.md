

**Decision Policy:**  
1. **If the customer's first order (a)** → **"Double points"**  
2. **If the order includes a store-brand item (e) AND was placed on Saturday/Sunday (f)** → **"Free shipping"**  
3. **If the order was placed through the app (c) AND the subtotal is ≥ CNY 200 (d)** → **"No promotion"**  
**Default:** **"CNY 20 off"**  

**Explanation:**  
- **Condition 1 (a):** Prioritizes first-time orders (a) for "Double points," aligning with examples where a was true and the correct label was "Double points" (e.g., OD04-001, OD04-006).  
- **Condition 2 (e AND f):** Ensures "Free shipping" overrides other promotions when store-brand items (e) and weekend placement (f) are true, resolving conflicts like OD04-002.  
- **Condition 3 (c AND d):** Applies "No promotion" for app orders (c) with subtotals ≥ CNY 200 (d), validated by OD04-008.  
- **Default ("CNY 20 off"):** Covers remaining cases, such as OD04-005 (d true but c false) or OD04-003 (none of the conditions met).  

**Uncertainty:**  
- **OD04-007** (a and c true) conflicts with the policy, as a alone triggers "Double points" but the correct label was "Free shipping." This suggests potential overlaps or unobserved interactions (e.g., a and c together).  
- **OD04-004** (f true) might require re-evaluating priority if f and e are both true, though the policy prioritizes e AND f over f alone.  

**Key Assumptions:**  
- The policy adheres to the training evidence, using each fact exactly once across conditions.  
- Conflicts like OD04-007 are unresolved but may stem from edge cases not captured in the data.