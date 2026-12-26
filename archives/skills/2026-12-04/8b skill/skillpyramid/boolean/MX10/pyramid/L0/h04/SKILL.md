---
name: MX-mx10-h04
description: |
  **Skill Induction for Instance H04**
---

**Skill Induction for Instance H04**

**Observations Established:**  
- **Condition a (service failure)** is true: The email explicitly states the internal processing service has failed.  
- **Condition d (deadline)** is true: A specific delivery deadline (09:00 on November 10) is stated.  
- **Condition e (sender is executive)** is true: Yue Lin is the Chief Operating Officer.  
- **Condition b (customer affected)** is false: The customer confirms their work is unaffected.  
- **Condition c (no workaround)** is false: A workaround is explicitly available.  
- **Condition f (urgent action requested)** is false: The sender asks to follow the usual schedule.  

**Priority Logic:**  
The three ordered conditions evaluated in sequence are:  
1. **Condition a (service failure)** → True → **P0**.  
2. **Condition (b AND d)** → False (b is false).  
3. **Condition (c OR e OR f)** → True (e is true) → **P2**.  

However, the first true condition (a) takes precedence, mapping to **P0**. The submitted label **P3** was incorrect.  

**Unresolved Alternative:**  
While **e (executive sender)** and **d (deadline)** are true, they do not override **a** in the priority hierarchy. The policy prioritizes service failures (a) as the most urgent (P0) regardless of other factors.  

**Instance-Specific Guidance:**  
- **Service failures (a)** always trigger **P0**, even if the customer is unaffected or a workaround exists.  
- **Deadline (d)** and **executive sender (e)** are secondary conditions but do not override **a**.  
- **P3** should only be used if all three conditions (a, b, c) are false.  

**Skill:**  
If an email reports a service failure (a), prioritize as **P0** regardless of other factors (e.g., customer impact, deadlines, or sender role). The presence of a deadline (d) or executive sender (e) does not override this rule.
