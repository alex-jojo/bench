---
name: HT-ht06-h11
description: |
  **Skill:** If the lead guest's intercity leg is a train (condition b is true), then the required hotel is **Yunbo Hotel**.
---

**Skill:** If the lead guest's intercity leg is a train (condition b is true), then the required hotel is **Yunbo Hotel**.  

**Explanation:**  
In the provided scenario, the lead guest takes a **high-speed train** (b is true), which satisfies condition **b**. Since this is the first true condition evaluated, the hotel is selected based on this rule. The other conditions (a, c, d, e, f) are either false or irrelevant here. The example confirms that **Yunbo Hotel** is the correct choice when **b** is true.  

**Unresolved Alternatives:**  
- If the intercity leg is a train (b is true), is **Yunbo Hotel** the only possible choice, or could other hotels also apply?  
- How do conditions like **d** (arrival after 22:00) interact with **b** in cases where multiple conditions are true?  

**Instance-Specific Guidance:**  
- Prioritize **condition b** (train) over others when it is true, as it directly maps to **Yunbo Hotel** in this case.  
- Ensure the lead guest’s intercity mode of transport is explicitly a train (not bus, flight, or car) to trigger **b**.
