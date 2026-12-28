---
name: MX-mx06-h09
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a) and no other overriding condition is met, prioritize as **P0**. However, if the sender explicitly requests urgent action (f), prioritize **P0** even if a is true. If the customer's business is unaffected (b) and no deadline (d) is mentioned, but a workaround exists (c), default to **P3** unless urgency (f) or service failure (a) is present.  

**Instance-Specific Guidance:**  
- **H09** triggers **a (service failure)** and **f (urgent request)**. Since **a** is checked first, **P0** is correct.  
- **Untested possibility:** If a service failure (a) occurs but the customer is unaffected (b), could the priority be lower? Evidence in **H09** shows a workaround exists (c), but **a** takes precedence.  
- **Alternative explanation:** The urgency (f) might suggest **P0**, but **a** is the first valid condition.  

**Label:** P0
