---
name: MX-mx05-h03
description: |
  **Skill:**
---

**Skill:**  
When evaluating email priority, prioritize conditions in the order: (a OR b) → (c OR d) → (e OR f). If (a OR b) is true, assign **P0**. If (c OR d) is true, assign **P1**. If (e OR f) is true, assign **P2**. Otherwise, assign **P3**.  

**Observations:**  
- In this case, **c** (no workaround) is true, triggering **P1** before checking **e** (executive).  
- **e** (executive) does not override **c** because **Condition 2** (c OR d) is evaluated first.  

**Unresolved Alternative:**  
If **Condition 2** were false, **e** (executive) would determine **P2**. However, **c** takes precedence here.  

**Guidance:**  
Always evaluate conditions in sequence. A **no workaround** (c) or **deadline** (d) supersedes an **executive sender** (e) unless the earlier conditions are false.
