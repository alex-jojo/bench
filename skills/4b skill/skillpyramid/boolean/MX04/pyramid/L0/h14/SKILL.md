---
name: MX-mx04-h14
description: |
  **Skill Induction**
---

**Skill Induction**  
The email reports a service failure (a), customer business is blocked (b), no workaround exists (c), and the sender is an executive (e) who explicitly requests urgent action (f). The first true condition (a) triggers a high-priority classification. However, the presence of multiple critical factors (a, b, c, f) suggests the priority should be **P0**. The user's submission of **P2** was incorrect because the service failure and urgent request (f) override lower priorities.  

**Observations**  
- **a** (service failure) is true → **P0**  
- **b** (customer business affected) is true → **P0**  
- **c** (no workaround) is true → **P0**  
- **e** (executive) and **f** (urgent action) reinforce **P0**.  

**Unresolved Alternative**  
If the service failure (a) is not explicitly tied to a critical deadline (d), but the sender is an executive (e) and asks for immediate action (f), could **P0** still apply? The conditions prioritize **a** as the first true factor, so **P0** is correct.  

**Skill**  
If the email reports a service failure (a), customer business is affected (b), no workaround exists (c), or the sender is an executive (e) requesting urgent action (f), **P0** is the priority. If none of these apply, evaluate deadlines (d) or defaults.  

**Instance-Specific Guidance**  
- **a, b, c, e, f** → **P0**  
- **d** → **P3** (unless combined with e/f).  
- **e/f** alone may not override a, but in this case, they do.
