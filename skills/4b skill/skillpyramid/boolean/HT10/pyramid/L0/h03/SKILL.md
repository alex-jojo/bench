---
name: HT-ht10-h03
description: |
  **Skill:**
---

**Skill:**  
When the lead guest arrives by train (condition b is true), the hotel is selected based on the first visit (e is true) and arrival after 22:00 (d is true). If the arrival is after 22:00, the hotel is likely "Qinglan Hotel".  

**Observation:**  
- **Condition b** (train arrival) is true.  
- **Condition d** (arrival at 23:10, after 22:00) is true.  
- **Condition e** (first visit) is true.  
- **Condition a** is false, **condition c** is true but not prioritized.  

**Unresolved Alternative:**  
If the hotel selection for condition b depends on the lead guest's solo trip (f is false), the correct hotel might be "Songting Hotel".  

**Conclusion:**  
The correct hotel is **Qinglan Hotel** (based on arrival after 22:00 and first visit), but the exact mapping remains untested due to insufficient constraints.
