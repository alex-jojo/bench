

Based on the analysis of the provided examples, the promotion rules can be inferred as follows:

1. **Double points** applies if the customer is a new member (a), is a member (b), and placed the order through the app (c).  
   - *Supporting examples*: H01, H12 (correct labels).  
   - *Counterexample*: H04 (incorrect submission, but conditions not met).  

2. **Free shipping** applies if the order is placed on Saturday (f) and the customer is a member (b).  
   - *Supporting examples*: H02, H06, H11 (correct labels).  
   - *Counterexample*: H05 (incorrect submission, but conditions not met).  

3. **CNY 20 off** applies if the subtotal is ≥200 (d) and the order includes a store-brand item (e).  
   - *Supporting examples*: H12 (correct label).  
   - *Counterexample*: H03 (incorrect label, but conditions not met).  

**Default**: If none of the above conditions are met, the promotion is **No promotion**.  

**Unresolved Alternatives**:  
- The condition for **CNY 20 off** might require additional constraints (e.g., excluding store-brand items or specific days).  
- The **Free shipping** rule may depend on the order channel (e.g., app vs. website) or other factors not explicitly captured in the examples.  

**Instance-Specific Guidance**:  
Prioritize conditions in the order:  
1. `a AND b AND c` → Double points  
2. `f AND b` → Free shipping  
3. `d AND e` → CNY 20 off  
Default: No promotion.  

This structure aligns with the majority of correct labels but requires further validation for edge cases like H03 and H12.