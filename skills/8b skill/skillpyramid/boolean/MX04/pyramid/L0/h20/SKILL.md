---
name: MX-mx04-h20
description: |
  **Skill:**
---

**Skill:**  
In cases where an email is sent by an executive (e), includes a stated deadline (d), or explicitly requests urgent action (f), the priority is **P2**. This overrides the default P3.  

**Observations:**  
- The email from an executive (e: true) and includes a deadline (d: true) and urgent request (f: true) triggered the third condition (d OR e OR f), mapping to **P2**.  
- The initial submission of **P3** was incorrect, confirming that the presence of any of d, e, or f elevates priority to **P2**.  

**Unresolved Alternative:**  
If multiple conditions (e.g., d, e, f) are true, the priority is still **P2**, as the first true condition (d, e, or f) determines the outcome. No evidence suggests conflicting priorities in this scenario.  

**Guidance:**  
Prioritize **P2** for emails from executives, with deadlines, or urgent requests. Default to **P3** only if none of these conditions apply.
