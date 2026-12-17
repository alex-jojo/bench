

**Skill:**  
When evaluating an email, follow these ordered conditions to determine priority:  

1. **(a AND b)** → **P0** (Service failure + customer impact).  
2. **(d AND e)** → **P1** (Deadline + executive sender).  
3. **(c OR f)** → **P2** (No workaround or urgent request).  
**Default:** **P3** (No urgent factors).  

**Instance-Specific Guidance:**  
- **P0** takes precedence over all other conditions if a service failure (a) and customer impact (b) are confirmed.  
- **P1** applies if a deadline (d) and executive sender (e) are present, even if other conditions (e.g., c or f) are also true.  
- **P2** is triggered by either no workaround (c) or an urgent request (f), overriding lower-priority conditions.  
- **P3** is the default if none of the above apply.  

**Unresolved Alternatives:**  
- If **e** (executive) or **f** (urgent request) co-occur without meeting higher conditions (e.g., d or a/b), **P2** is prioritized.  
- If **c** (no workaround) is true but **f** (urgent request) is also present, **P2** overrides **P0** if **a** or **b** are false.  
- The hierarchy ensures **P0** > **P1** > **P2** > **P3**, but exceptions may arise if conditions like **e** or **f** are explicitly stated.  

**Label:** Apply the first true condition in order. If none are met, use **P3**.