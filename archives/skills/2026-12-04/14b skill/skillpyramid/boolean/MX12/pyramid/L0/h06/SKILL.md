---
name: MX-mx12-h06
description: |
  Provisional Skill for Priority Assignment
---

### Provisional Skill for Priority Assignment

**Observations from H06:**
- **Condition 1 (P0):**  
  The email confirms a service failure (`a`), business impact (`b`), and no workaround (`c`). All three facts are explicitly stated. This triggers **P0** immediately, as per the task definition.  
  **Supporting Trajectory:** H06 explicitly states:  
  > "internal processing service has failed", "customer has confirmed their work is blocked", and "no workaround available."

- **Condition 2 (P1):**  
  Not applicable here, as Condition 1 already resolves the priority. However, the email also includes an explicit urgent request (`f`), which would independently justify **P1** if Condition 1 were false.

- **Condition 3 (P2):**  
  The sender is a **Project Specialist**, not an executive (`e` is false). Thus, this condition does not apply.

- **Default (P3):**  
  Overruled by Condition 1.

**Unresolved Alternatives:**  
- The email’s urgent request (`f`) might suggest **P1**, but the presence of **a + b + c** (Condition 1) takes precedence.  
- If a deadline (`d`) were stated, it would override Condition 1, but none is mentioned here.

**Instance-Specific Guidance:**  
Always prioritize **P0** when **a + b + c** are all true, even if other conditions (e.g., `f`) suggest urgency. The presence of a service failure, business impact, and no workaround is the strongest signal for immediate action.
