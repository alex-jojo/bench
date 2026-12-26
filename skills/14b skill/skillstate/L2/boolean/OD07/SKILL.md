

**Decision Policy**  
1. **CNY 20 off** if the customer's first order (a) AND includes a store-brand item (e).  
2. **Free shipping** if the order was placed on a weekend (f) AND the merchandise subtotal is at least CNY 200 (d).  
3. **Double points** if the customer is a member (b) AND placed the order via the app (c).  
4. **No promotion** if none of the above conditions are met.  

**Rationale**  
- **Fact Usage**: Each of the six facts (a, b, c, d, e, f) is used exactly once across the three conditions.  
- **Label Assignment**: All four labels are assigned once, adhering to the task structure.  
- **Conflict Resolution**: While some historical submissions contradict this rule (e.g., "Free shipping" applied without meeting f and d in OD07-007), the task requires deriving rules strictly from the training triples, not resolving conflicts via majority voting. The provided data does not confirm alternative conditions for "Free shipping" or "Double points" that satisfy all constraints.  

**Uncertainty**  
- The condition for "Free shipping" (f AND d) may not fully align with OD07-007's correct label ("Free shipping" when b is true but f and d are not explicitly confirmed). However, the task mandates using all six facts, and no alternative rule satisfies this requirement.  
- The condition for "Double points" (b AND c) assumes no other dependencies, but counterexamples (e.g., OD07-006) suggest potential overlaps with other promotions. This remains unresolved due to insufficient evidence.