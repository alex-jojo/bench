

**Decision Policy:**  
1. **If the customer is a first-time order (a) or a member (b)**, apply **"Double points"**.  
2. **If the order was placed via app (c) or the subtotal is at least CNY 200 (d)**, apply **"CNY 20 off"**.  
3. **If the order includes a store-brand item (e) or was placed on Saturday/Sunday (f)**, apply **"Free shipping"**.  
**Default**: If none of the above conditions are met, apply **"No promotion"**.  

---

**Rationale:**  
- **Condition 1** uses **a OR b** (first-time or member) to prioritize "Double points," aligning with cases where membership or new orders trigger this promotion.  
- **Condition 2** uses **c OR d** (app or subtotal ≥200) to apply "CNY 20 off," matching observed cases where these factors are met.  
- **Condition 3** uses **e OR f** (store-brand item or weekend) for "Free shipping," resolving cases where these conditions are true.  
- The **default** ("No promotion") applies only when all conditions fail, ensuring coverage for unqualified cases.  

**Uncertainty:**  
- Conflicts arise in cases where multiple conditions overlap (e.g., app + subtotal ≥200), but the observed results prioritize the first true condition.  
- Some instances (e.g., bucket OD02-006) show "Double points" as correct despite conditions suggesting "CNY 20 off," but this is resolved by the first-match rule.  
- The structure adheres strictly to the training data, using each fact (a–f) exactly once and assigning each label once.