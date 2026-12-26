

**Skill:**  
When evaluating an email's priority, follow these ordered conditions:  
1. **a (service failure)** → **P0**  
2. **b AND c (customer impact and no workaround)** → **P1**  
3. **d (deadline)** → **P2**  
Default: **P3**  

**Unresolved Alternative:**  
If **e (executive)** or **f (urgent request)** are true but not part of the three conditions, they do not override the default priority unless explicitly tied to a condition (e.g., **e AND f** for **P0**).  

**Instance-Specific Guidance:**  
- **Check conditions in order**: a → b AND c → d.  
- **Default to P3** if none are true.  
- **Executive (e)** or **urgent request (f)** alone do not elevate priority unless combined with other conditions (e.g., **e AND f** for **P0**).  

**Label:** P3  

**Rationale:**  
The email lacks service failure (a), customer impact (b), no workaround (c), or deadline (d). The sender is an executive (e), but **e** is not part of the three conditions. Since none of the three conditions are met, the default **P3** applies.