

**Skill:**  
If the email reports a service failure (a) is true → **P0**.  
If a is false, check if the customer's business is affected (b) is true → **P1**.  
If b is false, check if no workaround is available (c) is true → **P2**.  
If c is false, check if a deadline (d) is true → **P0**.  
If d is false, check if the sender is an executive (e) is true → **P0**.  
If e is false, check if an urgent request (f) is true → **P0**.  
If none of the above → **P3**.  

**Instance-Specific Guidance:**  
- **Deadline (d)** overrides all conditions (a, b, c) and assigns **P0**.  
- **Executive sender (e)** or **urgent request (f)** overrides lower-priority conditions (e.g., c) if true.  
- **Customer impact (b)** is prioritized over **no workaround (c)** if both are true.  
- **Service failure (a)** is the highest priority, overriding all other factors.  

**Unresolved Alternatives:**  
- If **d** and **c** are both true, **d** takes precedence (P0).  
- If **e** is true but **d** is false, **e** alone assigns **P0**.  
- If **f** is true but **d** is false, **f** overrides **c** (P0).  
- If **b** is true but **d** is also true, **d** takes precedence (P0).  

**Label:** P0 (if d, e, or f is true and a, b, c are false) or P1/P2 based on the first true condition in the order a → b → c.