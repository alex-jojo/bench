---
name: HT-ht05-h12
description: |
  **Skill:**
---

**Skill:**  
If the lead guest arrives by train (condition b is true), select **Yunbo Hotel**. This is supported by trajectory H12, where a high-speed train arrival triggered the correct selection. Other conditions (e.g., number of travelers, arrival time) were not decisive here. Unresolved: Whether other arrival methods (e.g., flight) map to different hotels remains untested.  

**Instance-specific guidance:**  
Prioritize the lead guest’s final intercity leg via train (condition b) as the primary rule for hotel selection. Default to other conditions (e.g., group size, arrival time) only if b is false.
