---
name: MX-mx04-h09
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The email's priority is determined by the first true condition among three ordered checks. The three conditions are:  
1. **Deadline (d)** → P1  
2. **Service failure and customer impact (a AND b)** → P0  
3. **Workaround or executive/urgent request (c OR e OR f)** → P2  
Default: P3.  

**Observations:**  
- The email includes a service failure (a), customer impact (b), a deadline (d), and a workaround (c).  
- The sender is not an executive (e is false), and no urgent request is made (f is false).  
- The first true condition is **d** (deadline), leading to **P1**.  

**Unresolved Alternatives:**  
- If a deadline is not present, the priority might depend on service failure and customer impact (a AND b).  
- If a workaround is unavailable (c is false), the third condition (c OR e OR f) might trigger P2.  

**Instance-Specific Guidance:**  
- Prioritize **P1** if a deadline is explicitly stated.  
- Use **P0** only if a service failure and customer impact are both confirmed without a deadline.  
- Default to **P3** if none of the conditions apply.  

**Markdown Skill:**  
```markdown  
If the email includes a stated deadline (d), prioritize P1. If a service failure (a) and customer impact (b) are confirmed without a deadline, prioritize P0. If a workaround (c) or executive/urgent request (e/f) is present, prioritize P2. Default to P3 if none apply.  
```
