---
name: HT-ht05-h14
description: |
  **Skill:**
---

**Skill:**  
When the lead guest is visiting the city for the first time (e) **and** arrives by train (b), the correct hotel is **Hechuan Hotel**, not Yunbo Hotel. This overrides the default and rules out Yunbo Hotel in this scenario.  

**Observations:**  
- e (first visit) = true  
- b (train arrival) = true  
- d (arrival after 22:00) = true  
- c (≥3 nights) = true  

**Unresolved Alternatives:**  
The conditions could also involve d (arrival after 22:00) and c (≥3 nights) if the ordering of conditions prioritizes them. However, the evidence here confirms that e AND b (first visit + train arrival) directly determines the selection of Hechuan Hotel.  

**Instance-Specific Guidance:**  
For trips with **e AND b**, always select **Hechuan Hotel**. Avoid Yunbo Hotel in such cases.
