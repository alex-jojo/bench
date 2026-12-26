---
name: HT-ht03-h20
description: |
  **Skill Induction:**
---

**Skill Induction:**

- **Observations:**  
  - Arrival at **22:30** on check-in date → **d = true** (arrival after 22:00).  
  - Three consecutive nights → **c = true**.  
  - High-speed train (intercity leg) → **b = true**.  
  - Correct label: **Yunbo Hotel**.  

- **Provisional Rule:**  
  If **d = true** (arrival after 22:00 on check-in date), select **Yunbo Hotel**.  

- **Unresolved Alternatives:**  
  - **c = true** (three nights) and **b = true** (train) could also influence the choice, but **d** was the first true condition in this case.  
  - The order of conditions (e.g., d > c > b) determines priority.  

- **Instance-Specific Guidance:**  
  Prioritize **d** (arrival time) when evaluating. If **d = true**, **Yunbo Hotel** is the correct choice. Otherwise, check **c** or **b**.  

**Cited Trajectory ID:** H20.
