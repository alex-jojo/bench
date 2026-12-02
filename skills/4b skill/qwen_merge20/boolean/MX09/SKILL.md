

**Skill:**  
If the email reports a service failure (**a**), the priority is **P0**. If the customer's business is affected (**b**), the priority is **P1**. If no workaround is available (**c**), the priority is **P2**. If a deadline (**d**) is stated, the priority is **P0**. If the sender is an executive (**e**) or explicitly asks for urgent action (**f**), the priority is **P0**. If none of these conditions are true, the priority defaults to **P3**.  

**Instance-Specific Guidance:**  
- **a (service failure)** takes precedence over all other conditions.  
- **b (customer affected)** is prioritized over **d, e, f** if **a** is false.  
- **c (no workaround)** is prioritized over **d, e, f** if **a** and **b** are false.  
- **d (deadline)**, **e (executive)**, and **f (urgent request)** are only considered if **a, b, c** are false.  
- **e (executive)** and **f (urgent request)** are not sufficient to override **a, b, c** if they are true.  

**Unresolved Alternatives:**  
- If **d (deadline)** is strictly enforced but **a, b, c** are false, the priority may depend on the urgency of the deadline.  
- If **e (executive)** or **f (urgent request)** are true but **a, b, c** are false, the priority is **P0**.  
- The default (**P3**) applies only if none of the conditions are met.  

**Example Application:**  
- **H01:** Executive (e) → **P0** (confirmed).  
- **H03:** No service failure (a), customer unaffected (b), no deadline (d) → **P3** (default).  
- **H05:** Service failure (a) → **P0**.  
- **H15:** Customer affected (b) → **P1**.  
- **H18:** Customer affected (b) → **P1** (not **P3** as per the skill).  

**Final Skill:**  
```markdown  
If **a (service failure)** is true → **P0**.  
Else if **b (customer affected)** is true → **P1**.  
Else if **c (no workaround)** is true → **P2**.  
Else if **d (deadline)** is true → **P0**.  
Else if **e (executive)** or **f (urgent request)** is true → **P0**.  
Else → **P3**.  
```