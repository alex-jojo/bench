

The decision policy is structured to prioritize conditions based on the observed training data, ensuring each fact (a-f) is used exactly once across the three conditions and the default. The labels are assigned to each condition and the default, with each label used exactly once. 

**Conditions and Default:**
1. **If the customer placed the order via the app (c) OR the subtotal is at least CNY 200 (d)** → **"CNY 20 off"**  
2. **If the customer is a first-time order (a) OR is a member (b)** → **"Double points"**  
3. **If the order includes a store-brand item (e) OR was placed on a weekend (f)** → **"Free shipping"**  
**Default**: **"No promotion"**  

**Rationale:**  
- **Condition 1** (c OR d) aligns with cases where the app channel or subtotal triggers "CNY 20 off" (e.g., OD03-005).  
- **Condition 2** (a OR b) prioritizes "Double points" for first-time members (e.g., OD03-006).  
- **Condition 3** (e OR f) covers "Free shipping" for store-brand items or weekend orders (e.g., OD03-007).  
- The **default** ("No promotion") applies when none of the conditions are met (e.g., OD03-008).  

**Uncertainty:**  
- The conflict between OD03-005 and OD03-006 (same facts triggering different labels) suggests overlapping conditions may require further refinement. However, the recorded results take precedence, and this structure aligns with the majority of observed outcomes.  

**Final Policy:**  
1. **(c OR d)** → **"CNY 20 off"**  
2. **(a OR b)** → **"Double points"**  
3. **(e OR f)** → **"Free shipping"**  
**Default**: **"No promotion"**