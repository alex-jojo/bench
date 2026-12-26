---
name: HT-ht02-h03
description: |
  **Provisional Skill**
---

**Provisional Skill**  
If the stay covers three consecutive nights (c) and the lead guest has visited the destination before (e = false), select the hotel mapped to this condition. This combination is true in this case, but the submitted "Qinglan Hotel" was incorrect, indicating the correct hotel differs.  

**Observations**  
- **c (three nights)** = true  
- **e (first visit)** = false  
- **d (arrival after 22:00)** = false  
- **b (train as final leg)** = false (flight used)  
- **a (meeting before 09:00)** = false (meeting at 09:30)  
- **f (≥2 travelers)** = true  

**Unresolved Alternatives**  
- The mapping between conditions and hotels remains unclear.  
- Other conditions (e.g., d OR f) may apply if c were false, but c is true here.  

**Instance-Specific Guidance**  
Prioritize conditions involving **c AND NOT e** over others. Avoid assuming mappings from prior submissions (e.g., Qinglan was incorrect here).
