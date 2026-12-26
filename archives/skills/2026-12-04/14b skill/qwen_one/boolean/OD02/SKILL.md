

### Skill: Promotion Selection Logic

**Rule 1:**  
If the **order includes a store-brand item (e)** and the **merchandise subtotal is ≥ CNY 200 (d)**, apply **"CNY 20 off"**.  
- *Supporting Trajectories:* H01 (d & e true → CNY 20 off), H10 (d true, e false → contradiction noted).  
- *Unresolved:* H13 (d true, e false, submitted CNY 20 off was incorrect) suggests this rule may not fully capture the condition.

**Rule 2:**  
If the **order was placed on Saturday or Sunday (f)**, apply **"Free shipping"**.  
- *Supporting Trajectories:* H02 (f true → Free shipping), H12 (f true → Free shipping).  
- *Unresolved:* H08 (f true, submitted No promotion was correct) contradicts this rule.

**Rule 3:**  
If the **order is via App (c)** and the **customer is a Member (b)**, apply **"Double points"**.  
- *Supporting Trajectories:* H06 (c false, b true → contradiction), H20 (c true, b true → Double points).  
- *Unresolved:* H06 (c false, b true → Double points) contradicts this rule.

**Default:**  
If none of the above rules apply, apply **"No promotion"**.  
- *Unresolved:* Cases like H08 (f true, a & b true, e true) show conflicts between rules and defaults.  

**Instance-Specific Guidance:**  
- **Prioritize Rule 1** (d & e) for "CNY 20 off" when both conditions are met.  
- **Rule 2** (f) for "Free shipping" may require additional checks (e.g., order channel or subtotal).  
- **Rule 3** (c & b) for "Double points" is inconsistent; verify with membership status and channel.  
- **Unresolved Alternatives:** Conflicts in H06, H08, H13, and H20 suggest overlapping conditions or missing constraints. Re-evaluate the order of rule evaluation.