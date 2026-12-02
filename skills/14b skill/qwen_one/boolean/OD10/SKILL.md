

### Skill Induction for Promotion Application

**Rule:**  
If the customer has no prior completed orders (a), is a "Member" (b), and the merchandise subtotal is at least CNY 200 (d), apply **"CNY 20 off"**.  
Otherwise, if the order was placed via the app (c) **and** the order was on a weekend (f) **and** includes a store-brand item (e), apply **"Double points"**.  
Otherwise, if the order includes a store-brand item (e) **and** the subtotal is at least CNY 200 (d), apply **"Free shipping"**.  
If none of the above conditions are met, apply **"No promotion"**.

**Supporting Trajectories:**  
- **H03, H16**: Confirmed "CNY 20 off" when a, b, d are true.  
- **H02, H05**: "Double points" was submitted but incorrect, suggesting the condition (c, f, e) may not apply in these cases.  
- **H12**: Contradiction in feedback suggests potential edge cases or data anomalies.  

**Unresolved Alternatives:**  
- The conditions for "Double points" and "Free shipping" are not fully confirmed due to conflicting feedback in some cases (e.g., H12).  
- The exact prioritization of conditions (e.g., whether "Free shipping" overrides "Double points") is not explicitly validated by the data.  

**Instance-Specific Guidance:**  
- Prioritize checking the "CNY 20 off" condition first, as it is explicitly supported by multiple correct submissions.  
- If "CNY 20 off" does not apply, evaluate "Double points" and "Free shipping" in the order of the rule, ensuring no fact is reused across conditions.  
- Treat "No promotion" as the fallback when all conditions fail.