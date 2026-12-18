---
name: priority-evaluation-based-on-ordered-conditions
description: |
  Determines email priority based on ordered conditions (a, b, c, d, e, f) with hierarchical overrides.
---

**Skill:**  
Evaluate priority using three ordered conditions:  
1. **Condition 1**: (a AND b) OR c → Assign **P0** (service failure, customer impact, or no workaround).  
2. **Condition 2**: d → Assign **P1** (deadline).  
3. **Condition 3**: e OR f → Assign **P2** (executive sender or urgent request).  
Default: **P3** (no conditions met).  

**When to Use**  
- When prioritizing emails based on service failures, customer impact, deadlines, or urgent requests.  

**Inputs / Expected Context**  
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), or f (urgent request).  

**Workflow**  
1. Check if **Condition 1** (a AND b) OR c is true → Assign **P0**.  
2. If not, check if **Condition 2** (d) is true → Assign **P1**.  
3. If not, check if **Condition 3** (e OR f) is true → Assign **P2**.  
4. If all conditions are false, assign **P3**.  

**Verification**  
- Confirm the first true condition in the ordered list determines the priority.  
- Ensure no condition is evaluated after a higher-priority condition is met.  

**Constraints / Guardrails**  
- **Condition 1** overrides all other conditions (a, b, c).  
- **Condition 2** (deadline) overrides **Condition 3** (e/f) if both are true.  
- **Condition 3** (e/f) is only evaluated if conditions 1 and 2 are false.  

**Output**  
- Priority level: **P0**, **P1**, **P2**, or **P3** based on the first true condition.
