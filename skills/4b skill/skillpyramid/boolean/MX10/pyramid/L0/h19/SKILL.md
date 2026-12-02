---
name: MX-mx10-h19
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The email reports a service failure (a) and includes a stated deadline (d). The first true condition (a) determines the priority as P0. However, if a deadline is explicitly stated (d), it may override a service failure if the customer is unaffected. The sender is not an executive (e is false), and no urgent request is made (f is false). The workaround availability (c is false) and customer unaffected (b is false) do not alter the priority once a service failure is confirmed.  

**Instance-Specific Guidance:**  
- **Priority Determination:** If the email reports a service failure (a) and no higher-priority condition (d, e, f) is met, default to P0.  
- **Deadline Consideration:** A stated deadline (d) does not override a service failure unless the customer is affected (b) or the sender is an executive (e).  
- **Unresolved Alternative:** If the service failure is confirmed but the customer is unaffected (b is false), the priority may still be P0 if the deadline (d) is not explicitly urgent.  

**Markdown Skill:**  
```markdown  
If the email reports a service failure (a) and no higher-priority condition (d, e, f) is met, prioritize as P0. Otherwise, use the default (P3).  
```
