---
name: HT-ht05-h13
description: |
  **Skill:** When the lead guest's final intercity leg is a train (condition b is true) and the stay is for three nights (condition c is true), the hotel is selected based on the lead guest's first visit status (e is false) and arrival time (d is true). The correct hotel is **Qinglan Hotel** in this scenario.
---

**Skill:** When the lead guest's final intercity leg is a train (condition b is true) and the stay is for three nights (condition c is true), the hotel is selected based on the lead guest's first visit status (e is false) and arrival time (d is true). The correct hotel is **Qinglan Hotel** in this scenario.  

**Explanation:**  
- **Condition b** is true (train arrival) and **condition c** is true (three-night stay).  
- **Condition a** is false (meeting at 09:30, not before 09:00).  
- **Condition d** is true (arrival at 22:30, after 22:00 cutoff).  
- **Condition e** is false (lead guest has visited before).  
- **Condition f** is true (two travelers).  

Since **condition b** is the first true condition, the hotel is determined by the train arrival and three-night stay. The correct label **Qinglan Hotel** aligns with the scenario where the lead guest’s train arrival and arrival timing (after 22:00) qualify for this hotel.  

**Unresolved Alternative:** If the lead guest had taken a flight (making **b** false), the default (Qinglan Hotel) might still apply, but this case confirms **b** directly leads to Qinglan.
