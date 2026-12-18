---
name: HT-ht10-h05
description: |
  Skill Induction for Instance H05 with condition evaluation reuse
---

**Skill Induction for Instance H05**  
**Observations:**  
- **Condition a (meeting before 09:00)**: True (08:30 start).  
- **Condition b (train intercity leg)**: True (high-speed train).  
- **Condition c (3 consecutive nights)**: True (3-night stay).  
- **Condition e (first visit)**: True (lead guest's first visit).  
- **Condition f (multiple travelers)**: False (only lead guest).  

**Evaluation Logic:**  
[reuse skill: condition-order-evaluation | when: conditions a, b, c | provides: first true condition]  
The first true condition is **a**, which triggers its associated hotel. Historical feedback rules out Hechuan for this scenario, so verify the mapping between **a** and the correct hotel (e.g., Songting or Qinglan) for future cases.  

**Instance-Specific Guidance:**  
If **a** is mapped to **Songting Hotel**, it would be the correct choice here. Avoid selecting **Hechuan** for cases where **a** is true.
