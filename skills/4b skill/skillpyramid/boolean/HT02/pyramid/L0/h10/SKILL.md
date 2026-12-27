---
name: HT-ht02-h10
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg is a train (condition **b** is true), then the required hotel is **Hechuan Hotel**. This is determined by the first true condition in the evaluation sequence.  

**Evidence:**  
- In the provided example, the lead guest takes a high-speed train (a train), making **b = true**. Since **a = false** and **b = true**, the first true condition is **b**, leading to the selection of **Hechuan Hotel**.  

**Unresolved Alternatives:**  
- If the lead guest arrives by flight or bus (where **b = false**), the next condition (**d** for arrival time) or **c** (three-night stay) may apply. However, the example confirms that **b** directly maps to **Hechuan Hotel**.  
- The role of **d** (arrival time) and **c** (stay duration) remains untested in this instance, but they are part of the conditions for other scenarios.  

**Instance-Specific Guidance:**  
- Prioritize **condition b** (train) when applicable. If **b** is true, **Hechuan Hotel** is the correct choice.  
- If **b** is false, evaluate **d** (arrival time) and **c** (stay duration) next, but their specific mappings to hotels are not determined here.  

**Label:** Hechuan Hotel
