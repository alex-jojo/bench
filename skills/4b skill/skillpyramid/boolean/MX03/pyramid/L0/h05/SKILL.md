---
name: MX-mx03-h05
description: |
  **Skill:**
---

**Skill:**  
If the email states a deadline (d) and the sender explicitly asks for urgent or immediate action (f), the priority is **P1**. However, if the email reports a service failure (a) or has no workaround (c), the priority is **P0** or **P2** respectively. The sender's role (e) or customer impact (b) do not directly affect the priority in this scenario.  

**Observations:**  
- **H05** (deadline: true, urgent action: true) → **P1** (correct).  
- **H05** (no workaround: true) → default (c) would be **P3**, but deadline (d) takes precedence.  

**Unresolved Alternatives:**  
- If a deadline (d) and urgent action (f) are both true, the priority is **P1**.  
- If a deadline is near but no urgent action is requested, the priority may still be **P1** (d).  
- If the sender is an executive (e) but no deadline or urgent action is mentioned, the priority defaults to **P3** (c).  

**Instance-Specific Guidance:**  
- Always check for deadlines (d) and urgent action (f) first.  
- If no workaround (c) is mentioned, default to **P3** unless overridden by a deadline.  
- Executive status (e) or customer impact (b) may not directly influence priority in this context.
