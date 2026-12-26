---
name: HT-ht04-h20
description: |
  **Skill:**
---

**Skill:**  
If all three conditions (a, b, c) are false, the default hotel is **Songting Hotel**.  

**Observations:**  
- In this case, **a** (meeting before 09:00) is false (meeting at 09:30), **b** (train as final leg) is false (flight used), and **c** (≥3 nights) is false (1-night stay).  
- All three conditions being false triggers the default, which maps to **Songting Hotel**.  

**Unresolved Alternatives:**  
- The mapping of other conditions (e.g., **d**, **e**, **f**) to hotels is not tested here.  
- The default hotel could vary in other scenarios where conditions differ.  

**Instance-Specific Guidance:**  
When **a**, **b**, and **c** are all false, **Songting Hotel** is the fallback choice.
