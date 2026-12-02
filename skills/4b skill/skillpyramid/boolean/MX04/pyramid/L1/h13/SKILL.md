---
name: MX-mx04-h13
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The email's priority is determined by the first of the following conditions met:  
1. **If** the email reports a service failure (a), the customer's business is affected (b), or no workaround is available (c), **then** priority is **P0**.  
2. **If** the email states a deadline (d), **[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]**, or explicitly requests urgent/immediate action (f), **then** priority is **P1**.  
3. **Default**: If none of the above, priority is **P3**.  

**Unresolved Alternatives:**  
- The email may include multiple conditions (e.g., both c and f true), but the first condition (a, b, c) takes precedence.  
- The mapping of "no workaround available" (c) to P0 is confirmed in this case, but other combinations (e.g., d or f alone) may require further validation.  

**Instance-Specific Guidance:**  
- Check for **a, b, or c** first. If any is true, label as **P0**.  
- If none of a–c are true, check **d, e, or f**. If any is true, label as **P1**.  
- Otherwise, default to **P3**.  

**Example Trajectory ID:** H13.
