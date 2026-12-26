

**Skill:**  
When evaluating an email's priority, follow these ordered conditions:  
1. **Condition 1**: `(a AND b) OR c` → If true, assign **P0** (service failure, customer impact, or no workaround).  
2. **Condition 2**: `d AND (NOT f)` → If true, assign **P1** (deadline without explicit urgency).  
3. **Condition 3**: `e AND b` → If true, assign **P2** (executive sender with customer impact).  
Default: **P3** (no urgent factors).  

**Instance-Specific Guidance:**  
- **P0** is prioritized for service failures, customer impact, or lack of workarounds.  
- **P1** applies if a deadline exists and no urgent request is made.  
- **P2** is triggered by executives with customer impact, overriding deadlines or urgency unless explicitly stated.  
- **P3** is the default if none of the above conditions are met.  

**Unresolved Alternatives:**  
- Conflicts arise when conditions overlap (e.g., `b` in both Condition 1 and 3). Prioritize the first true condition in the order listed.  
- Ambiguity exists if `f` (urgent request) is not explicitly addressed in the conditions, but sources indicate it may trigger **P2** or **P0** depending on context.  

**Label:**  
Determine priority by evaluating the conditions in sequence, using the first true condition to assign the corresponding priority.