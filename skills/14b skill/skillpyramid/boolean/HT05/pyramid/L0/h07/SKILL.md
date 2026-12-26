---
name: HT-ht05-h07
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's first visit to the destination (e) and arrives at the hotel after 22:00 on the check-in date (d), prioritize **Hechuan Hotel**.  

**Observations:**  
- **e = true** (first visit to the city).  
- **d = true** (arrival at 22:30 on check-in date).  
- **b = true** (final intercity leg via high-speed train).  
- **c = false** (only two nights booked).  
- **a = false** (meeting starts at 09:30, after 09:00).  
- **f = false** (traveling alone).  

**Inference:**  
The conditions **e AND d** (first visit + late arrival) likely map to **Hechuan Hotel** (not Qinglan), as Qinglan was submitted incorrectly. The rule **e AND d → Hechuan Hotel** is supported by this case. Other possibilities (e.g., **b → Yunbo Hotel**) remain untested here.  

**Unresolved Alternatives:**  
- The role of **b** (train arrival) and **c** (night count) in other scenarios is unclear.  
- The default hotel for unmet conditions is unspecified.  

**Cite:** Trajectory H07.
