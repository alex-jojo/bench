---
name: HT-ht06-h19
description: |
  **Skill:**
---

**Skill:**  
When condition **a** (meeting before 09:00 on the morning after check-in) is true, the hotel is **Songting Hotel**. If the submitted label is incorrect, the correct hotel is **Songting Hotel**.  

**Reasoning:**  
- The input satisfies **a** (08:30 meeting) and **e** (first visit), but **a** is the first true condition.  
- The user submitted **Yunbo Hotel**, which is incorrect.  
- The correct hotel for **a** is **Songting Hotel** (as per the feedback).  

**Unresolved Alternative:**  
If **a** is false, the hotel could be determined by **d** (arrival after 22:00), but in this case, **a** is true, so **Songting Hotel** is the correct choice.  

**Instance-Specific Guidance:**  
- Always prioritize **a** if true.  
- **Yunbo Hotel** is invalid for **a**.  
- Confirm **Songting Hotel** when **a** is true.
