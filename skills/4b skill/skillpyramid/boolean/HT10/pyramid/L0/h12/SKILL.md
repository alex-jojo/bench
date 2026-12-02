---
name: HT-ht10-h12
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg is a train (condition b is true), the required hotel is **Yunbo Hotel**.  

**Explanation:**  
In the provided example, the lead guest takes a high-speed train (b = true), which satisfies condition b. Since this is the first true condition evaluated, the hotel is selected as **Yunbo Hotel**. Other conditions (e.g., c = true for three nights, d = true for arrival after 22:00) are not required to trigger a different hotel in this case.  

**Unresolved Alternatives:**  
- If the lead guest takes a train (b = true) but other conditions (e.g., e = true for first visit) apply, the hotel selection might differ.  
- The mapping between condition b and "Yunbo Hotel" is confirmed here but requires further validation in other scenarios.  

**Instance-Specific Guidance:**  
- Prioritize condition b (train) over other conditions when it is true.  
- Ensure the arrival time meets the 22:00 cutoff (d = true) if applicable, but this is not required in this case.
