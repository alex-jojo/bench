---
name: HT-ht04-h13
description: |
  **Skill:**
---

**Skill:**  
When the lead guest's final intercity leg is **not** a train (b = false), the trip duration is **less than three nights** (c = false), and the first meeting occurs **after 09:00** (a = false), the **default** hotel **Hechuan Hotel** is selected.  

**Observations from H13:**  
- **b = false** (flight, not train).  
- **c = false** (1-night stay).  
- **a = false** (meeting at 14:00).  
- All three conditions (a, b, c) are false → **default** applies.  

**Unresolved Alternatives:**  
- The mapping of conditions to hotels (e.g., which condition corresponds to which hotel) is not fully confirmed by this example alone.  
- Other combinations of conditions (e.g., d or e) may also influence the outcome in different cases.  

**Instance-Specific Guidance:**  
For trips with **<3 nights**, **non-train arrivals**, and **meetings after 09:00**, **Hechuan Hotel** is the fallback choice.
