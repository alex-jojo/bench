---
name: HT-ht01-h17
description: |
  **Skill:** When the lead guest's final intercity leg is a train (b = true), the hotel is not \"Songting Hotel\". The correct choice must align with the first true condition (b) and exclude Songting in this scenario.
---

**Skill:** When the lead guest's final intercity leg is a train (b = true), the hotel is not "Songting Hotel". The correct choice must align with the first true condition (b) and exclude Songting in this scenario.  

**Observations:**  
- **b = true** (high-speed train) overrides other conditions.  
- **a = false**, **c = false**, **d = false**, **e = false**, **f = false** (no other conditions apply).  
- The correct hotel is not "Songting Hotel" (feedback confirms this).  

**Unresolved Alternatives:**  
- The mapping of condition **b** to a specific hotel (e.g., "Yunbo Hotel") is not determined by this example.  
- Other conditions (e.g., d, c) may influence the choice in different scenarios, but they are false here.  

**Instance-Specific Guidance:**  
- If **b = true**, prioritize hotels other than "Songting Hotel".  
- Verify the lead guest’s intercity leg type (train vs. bus/flight/car) to apply condition **b** correctly.
