

### Skill Induction for Promotion Selection

**Key Rule:**  
If the customer is a **Member** (b), the **merchandise subtotal is ≥ CNY 200** (d), and the order **includes a store-brand item** (e), then **"Double points"** is applied. This condition takes priority over others.  

**Secondary Rule:**  
If the customer has **no prior completed orders** (a), the order includes a **store-brand item** (e), and the order was placed on **Saturday or Sunday** (f), then **"CNY 20 off"** is applied.  

**Tertiary Rule:**  
If the order was placed on **Saturday or Sunday** (f) and includes a **store-brand item** (e), then **"Free shipping"** is applied.  

**Default:**  
If none of the above conditions are met, the promotion is **"No promotion"**.  

**Supporting Trajectory IDs:**  
- **H01, H03, H04, H10** confirm the "Double points" rule when **b, d, e** are true.  
- **H02, H07, H16, H20** align with the "CNY 20 off" rule when **a, e, f** are true.  
- **H12, H18** validate the "Free shipping" rule when **e, f** are true.  

**Unresolved Alternatives:**  
- The exact priority of conditions (e.g., whether "Free shipping" overrides "CNY 20 off" when both apply) is not fully clarified by the data.  
- The role of **order channel** (c) or **membership status** (b) in edge cases (e.g., H07) remains ambiguous.  

**Instance-Specific Guidance:**  
- Always check for **b, d, e** first, as "Double points" is the highest-priority promotion.  
- If **a, e, f** are true and **b, d, e** are false, apply "CNY 20 off".  
- If **e, f** are true and **b, d, e** are false, apply "Free shipping".  
- Otherwise, default to "No promotion".