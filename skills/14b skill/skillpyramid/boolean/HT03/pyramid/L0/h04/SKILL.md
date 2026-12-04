---
name: HT-ht03-h04
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg into the destination is by **train** (condition `b = true`), select **Yunbo Hotel**.  

**Observations:**  
- The lead guest took a **high-speed train** (train type satisfies `b = true`).  
- The submission of **Songting Hotel** was incorrect, implying the correct label maps to `b = true`.  
- Other conditions (`a = false`, `d = false`) and the default are irrelevant here.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `e = true` or `c = true`) mapping to different hotels.  
- The exact mapping between conditions and labels remains partially ambiguous without additional data.  

**Instance-Specific Guidance:**  
Prioritize **condition `b`** when the final intercity leg is a train. Use **Yunbo Hotel** in such cases.
