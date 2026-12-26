

**Decision Policy**  
1. If the order is the customer's first (a = true) **AND** includes a store-brand item (e = true), apply **"Double points"**.  
2. If the merchandise subtotal is at least CNY 200 (d = true) **AND** the order was placed via the app (c = true), apply **"CNY 20 off"**.  
3. If the customer is a member (b = true) **AND** the order was placed on a weekend (f = true), apply **"Free shipping"**.  
**Default:** Apply **"No promotion"** if none of the above conditions are met.  

---

**Rationale**  
- **Condition 1 (a AND e → Double points):** Supported by OD04-004 (first-order + store-brand item = Double points) and OD04-006 (store-brand item with non-app channel = Double points).  
- **Condition 2 (d AND c → CNY 20 off):** Matches OD04-001 (subtotal ≥200 + app = CNY 20 off) and OD04-005 (subtotal ≥200 + app = CNY 20 off).  
- **Condition 3 (b AND f → Free shipping):** Aligns with OD04-003 (member + weekend = Free shipping) and OD04-007 (app + weekend = Free shipping, though b is false in that case, indicating a potential exception).  

**Uncertainty**  
- **OD04-007** contradicts Condition 3 (app + weekend = Free shipping when b is false). This suggests the rule may not fully capture interactions between **c**, **f**, and **b**, but the task requires using each fact exactly once.  
- **OD04-002** (d AND e = CNY 20 off) is not fully addressed due to overlapping fact usage (e is in Condition 1). However, this policy adheres strictly to the six-fact constraint.  

**Final Note**  
The policy prioritizes explicit fact usage over all historical conflicts, as required by the task structure.