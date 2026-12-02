

### Skill Induction

**Rule:**  
If the order includes a store-brand item **and** the subtotal is at least CNY 200, apply **"Double points"**.  
Otherwise, if the subtotal is at least CNY 200, apply **"CNY 20 off"**.  
Otherwise, if the order was placed on Saturday or Sunday, apply **"Free shipping"**.  
Otherwise, apply **"No promotion"**.  

**Supporting Trajectories:**  
- **H04** and **H19** both include a store-brand item and meet the subtotal threshold, resulting in **"Double points"**.  
- **H02** has a subtotal ≥200 but no store-brand item, resulting in **"CNY 20 off"**.  
- **H20** and **H03** include store-brand items and were placed on weekends, resulting in **"Free shipping"**.  

**Unresolved Alternatives:**  
- **H06** (first order, store-brand item, subtotal <200) and **H07** (member, store-brand item, subtotal ≥200, weekend) suggest that the rule might not fully capture edge cases, such as interactions between membership status or order channel.  
- **H05** (store-brand item, subtotal ≥200, weekend) contradicts the rule by returning **"No promotion"** instead of **"Double points"** or **"Free shipping"**.  

**Instance-Specific Guidance:**  
Prioritize **store-brand item + subtotal ≥200** for **"Double points"**, and ensure **"Free shipping"** applies strictly to weekend orders with store-brand items. Re-evaluate cases where the rule fails (e.g., **H05**) to refine conditions.