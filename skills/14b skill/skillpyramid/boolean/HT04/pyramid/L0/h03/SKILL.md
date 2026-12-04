---
name: HT-ht04-h03
description: |
  **Provisional Skill (Instance-specific guidance):**
---

**Provisional Skill (Instance-specific guidance):**  
If the stay includes three consecutive nights (c) **AND** arrival is at or after 22:00 on the check-in date (d), select **Songting Hotel**.  

**Supporting Observations:**  
- In trajectory **H03**, the conditions `c = true` (three consecutive nights) and `d = true` (arrival at 22:30) were met, leading to the correct label **Songting Hotel**.  
- Other conditions (e.g., `b = true` for high-speed train, `f = false` for solo travel) were not evaluated because the first applicable condition (`c AND d`) was true.  

**Unresolved Alternatives:**  
- The ordering of conditions (e.g., whether `c AND d` precedes `b AND NOT e`) is critical but not explicitly defined. Alternative mappings (e.g., `b AND NOT e` for Yunbo Hotel) remain plausible in other cases.  
- The default hotel (Qinglan) is untested here but would apply if all conditions fail.  

**Future Cases:**  
Prioritize `c AND d` → Songting Hotel. If false, evaluate subsequent conditions in order.
