---
name: MX-mx06-h07
description: |
  **Skill:**
---

**Skill:**  
If the email includes a deadline (d), an executive sender (e), or an urgent request (f), prioritize as **P2**. If no workaround (c) or customer impact (b) is present, check for deadlines/urgent requests. If no conditions apply, default to **P3**.  

**Observations:**  
- **d (deadline)**: "delivery must be completed by 09:00 on November 10"  
- **e (executive)**: "Yue Lin, Chief Operating Officer"  
- **f (urgent request)**: "This is urgent. Please act immediately"  
- **c (no workaround)**: "There is currently no workaround available"  

**Analysis:**  
The email triggers **d, e, f** (deadline, executive, urgent request), which maps to **P2** under the prioritization rule. The presence of **c (no workaround)** does not override this due to the condition order.  

**Unresolved Alternative:**  
If a deadline/urgent request (d/e/f) and no workaround (c) coexist, does the priority shift to **P0** (service failure)? The current rule prioritizes d/e/f over c, but this could conflict with the "no workaround" condition. Further examples are needed to clarify.  

**Instance-Specific Guidance:**  
- Prioritize **P2** when deadlines/urgent requests (d/e/f) are explicitly stated.  
- If no workaround (c) is present, it does not override the deadline/urgent condition.  
- Always check the condition order: a → d/e/f → c/b → default.
