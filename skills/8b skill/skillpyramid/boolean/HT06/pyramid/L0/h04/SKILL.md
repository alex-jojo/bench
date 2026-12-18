---
name: HT-ht06-h04
description: |
  **Skill Induction:**
---

**Skill Induction:**  
In cases where the lead guest arrives via a high-speed train (b = true) and the stay is for two consecutive nights (c = false), the required hotel is **Yunbo Hotel**. This is inferred from the example where the lead guest's train arrival (b = true) and first visit (e = true) triggered a condition that maps to Yunbo Hotel, which was not the initially submitted (incorrect) choice of Songting Hotel.  

**Observations:**  
- **b = true** (high-speed train) and **e = true** (first visit) are both true in this instance.  
- The submitted label (Songting Hotel) was incorrect, suggesting that the correct mapping for b = true or e = true corresponds to Yunbo Hotel.  
- **c = false** (two nights < three consecutive nights) and **d = false** (arrival at 20:30 < 22:00) do not override the earlier true condition (b).  

**Unresolved Alternatives:**  
- The mapping between conditions and hotels (e.g., b = true → Yunbo Hotel) remains untested for other instances.  
- The role of **e = true** (first visit) in selecting the hotel is not independently confirmed.  

**Guidance:**  
Prioritize hotels associated with train arrivals (b = true) or first visits (e = true) when applicable. Verify if the stay duration (c) or arrival time (d) might override these conditions in future cases.
