---
name: HT-ht07-h05
description: |
  **Skill:**
---

**Skill:**  
If condition **a** is true (a meeting starts strictly before 09:00 on the day after check-in), select **Songting Hotel**.  

**Observations:**  
- In the provided instance, **a** was true (meeting at 08:20), and **Songting Hotel** was correctly selected.  
- Conditions **b** (intercity by car) and **c** (three nights) were false, so **a** was the first true condition.  
- **d** (arrival after 22:00) was also true, but **a** took precedence due to evaluation order.  

**Unresolved Alternatives:**  
- It is possible that **d** could map to another hotel, but the example does not confirm this.  
- The role of **f** (multiple travelers) or **e** (first visit) remains untested in this case.  

**Guidance:**  
Prioritize **a** over **d** when both are true. Use **Songting Hotel** for scenarios where **a** applies.
