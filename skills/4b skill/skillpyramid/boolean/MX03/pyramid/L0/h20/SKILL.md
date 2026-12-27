---
name: MX-mx03-h20
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The email reports a service failure (a) and the sender explicitly asks for urgent action (f), but the first true condition (a) determines the priority. When a service failure is reported, the priority is **P0**, regardless of other factors like deadlines or executive involvement. However, if the service failure is confirmed but the customer's business is unaffected (b is false), the deadline (d) and executive status (e) do not override the service failure condition.  

**Unresolved Alternatives:**  
- If a service failure is reported (a) but no workaround is available (c), the priority may escalate further.  
- If the deadline (d) is near and the sender is not an executive (e is false), the priority might default to P1 or P2.  

**Instance-Specific Guidance:**  
- **Service failure (a)** always takes precedence over other conditions (b, d, e, f).  
- **Deadline (d)** and **executive status (e)** are only relevant if a is false.  
- **Urgent request (f)** is only relevant if a is false.  

**Skill (Markdown):**  
```markdown  
If the email reports a service failure (a), prioritize as **P0**. Otherwise, check for a deadline (d) or executive involvement (e). If no deadline or executive, use the default (P3).  
```
