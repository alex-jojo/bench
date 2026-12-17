

Based on the analysis of the provided examples, the promotion rules can be inferred as follows:

**Skill:**  
The promotion applied depends on the following priority conditions:  
1. **Double points** applies if the customer has no prior orders (`a`) and placed the order via the app (`c`).  
2. **CNY 20 off** applies if the customer is a member (`b`) and the subtotal is ≥200 (`d`).  
3. **Free shipping** applies if the order includes a store-brand item (`e`) or was placed on a weekend (`f`).  
If none of the above conditions are met, the default is **No promotion**.  

**Instance-Specific Guidance:**  
- The correct label for **H05** ("CNY 20 off") and **H17** ("CNY 20 off") aligns with the second condition (b AND d), but exceptions like **H10** (where d and e are true but the label is "No promotion") suggest potential overlaps or overrides not fully captured in the current structure.  
- **Unresolved Alternatives:** The interaction between store-brand items (`e`) and weekend orders (`f`) for "Free shipping" may require further refinement, as seen in conflicting cases like **H03** and **H13**.  

**Key Observations:**  
- The priority order of conditions is critical: the first true condition determines the label.  
- Membership status (`b`) and subtotal (`d`) are strong indicators for "CNY 20 off", while app usage (`c`) and prior orders (`a`) are key for "Double points".  
- Store-brand items (`e`) and weekend orders (`f`) are tied to "Free shipping", but exceptions exist (e.g., **H10**).  

This skill should be applied cautiously, with attention to edge cases where multiple conditions might overlap.