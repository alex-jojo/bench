

**Decision Policy**  
1. **Condition 1**: If the customer is a first-time order (a) **and** a member (b), apply **"Double points"**.  
2. **Condition 2**: If the order was placed via the app (c), apply **"CNY 20 off"**.  
3. **Condition 3**: If the order includes a store-brand item (e) **or** was placed on a weekend (f) **or** the subtotal is at least CNY 200 (d), apply **"Free shipping"**.  
4. **Default**: If none of the above conditions are met, apply **"No promotion"**.  

**Key Justifications**:  
- **Condition 1** (a ∧ b → "Double points") aligns with bucket OD06-005 (correct label "Double points" when a and b are true) and resolves conflicts in OD06-003 (correctly overrides "Free shipping" submissions).  
- **Condition 2** (c → "CNY 20 off") addresses cases like OD06-002 (correct label "CNY 20 off" when c is true, despite conflicting submissions).  
- **Condition 3** (e ∨ f ∨ d → "Free shipping") incorporates evidence from OD06-006 (correct "Free shipping" for e or d) and OD06-007 (correct "No promotion" when none of e, f, or d are true).  
- **Default** ("No promotion") ensures consistency when no conditions apply, as seen in OD06-007.  

**Uncertainty**:  
- Overlapping conditions (e.g., a ∧ b ∧ e) may require further clarification, but the priority of conditions (first-match order) resolves ambiguity based on training data.  
- The interaction between "CNY 20 off" (Condition 2) and "Free shipping" (Condition 3) is resolved by Condition 2’s lower priority.  

**Label Assignment**:  
- "Double points" → Condition 1  
- "CNY 20 off" → Condition 2  
- "Free shipping" → Condition 3  
- "No promotion" → Default