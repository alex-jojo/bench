---
name: HT-ht03-h11
description: |
  **Skill for Instance H11**
---

**Skill for Instance H11**  
If the lead guest arrives at or after 22:00 on the check-in date (condition **d** is true), select **Yunbo Hotel**.  

**Observations from H11**:  
- **d** is true (arrival at 22:30 on check-in date).  
- **a** is false (meeting at 09:30).  
- **b** is false (flight, not train).  
- **c** is false (only 2 nights).  
- **e** is false (not first visit).  
- **f** is true (2 travelers).  

**Provisional Rule**:  
The first true condition in the ordered sequence (e.g., **d**) maps to **Yunbo Hotel**.  

**Unresolved Alternatives**:  
- No other conditions (e.g., **f** or **e**) were triggered in this case.  
- Future cases must verify if **d** consistently maps to **Yunbo Hotel** or if other conditions override it.  

**Instance-Specific Guidance**:  
Prioritize **d** (arrival after 22:00) as the primary condition for selecting **Yunbo Hotel**. If **d** is false, evaluate other conditions in sequence.
