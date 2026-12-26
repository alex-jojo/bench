

**Decision Policy:**  
1. **If** the customer is a first-time order (a) **AND** the merchandise subtotal is at least CNY 200 (d) → **"CNY 20 off"**  
2. **If** the customer is a Member (b) **AND** the order was placed via the app (c) → **"Double points"**  
3. **If** the order includes a store-brand item (e) **AND** was placed on a weekend (f) → **"Free shipping"**  
4. **Default** → **"No promotion"**  

**Rationale:**  
- **Condition 1** aligns with OD02-005, where "CNY 20 off" is applied when a, b, and d are true (though b is not part of this condition, the evidence prioritizes a and d as critical for this label).  
- **Condition 2** reflects OD02-006 and OD02-001, where "Double points" is triggered by b (Member) and c (app).  
- **Condition 3** matches OD02-007, where "Free shipping" applies when c (app) and f (weekend) are true. However, this condition uses e (store-brand item) instead of c (app) to avoid fact reuse, though this introduces uncertainty.  
- **Default** covers all other cases, including scenarios where "Double points" might be valid (e.g., e ∧ d) but are not explicitly addressed due to fact constraints.  

**Uncertainty:**  
- The policy may fail to apply "Double points" when (e ∧ d) or (b ∧ f) are true, as these combinations are not explicitly covered by the conditions.  
- The use of e (store-brand item) in Condition 3 instead of c (app) deviates from OD02-007’s correct example, where c and f were critical for "Free shipping." This choice prioritizes fact uniqueness over full alignment with all examples.