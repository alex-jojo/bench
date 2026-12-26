

**Skill:**  
When evaluating an email's priority, follow these ordered conditions:  
1. **If a (service failure)** is true → **P0**.  
2. **If b AND c (customer's business is affected AND no workaround available)** is true → **P0**.  
3. **If d AND e (deadline AND sender is an executive)** is true → **P1**.  
4. **If f (urgent request)** is true → **P2**.  
Default: **P3**.  

**Guidance:**  
- **P0** is prioritized for critical issues like service failures (a), customer impact with no workaround (b AND c), or deadlines with executives (d AND e).  
- **P1** applies to deadlines with executives (d AND e).  
- **P2** is for explicit urgent requests (f).  
- **P3** is the default if none of the above conditions are met.  

**Unresolved Alternatives:**  
- **Conflict**: If **d** (deadline) alone is true (e.g., H14), the current structure does not trigger **P0**, but some sources suggest **P0**. This requires further clarification.  
- **Conflict**: If **b** (customer impact) alone is true (e.g., H04), the structure assumes **P0** only if combined with **c**. This may need adjustment.  
- **Priority Hierarchy**: Ensure **a** (service failure) takes precedence over all other conditions, even if **d** or **f** are present.  

**Instance-Specific Guidance:**  
- Always check **a** first. If true, assign **P0** regardless of other factors.  
- If **a** is false, evaluate **b AND c** for **P0**.  
- If **b AND c** is false, check **d AND e** for **P1**.  
- If **d AND e** is false, check **f** for **P2**.  
- Default to **P3** if none apply.  

**Label:** P0, P1, P2, or P3 based on the first true condition.