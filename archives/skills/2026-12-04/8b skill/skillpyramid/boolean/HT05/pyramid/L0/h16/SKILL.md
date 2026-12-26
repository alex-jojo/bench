---
name: HT-ht05-h16
description: |
  **Skill:** If condition **b** (lead guest's final intercity leg is a train) is true, select **Yunbo Hotel**.
---

**Skill:** If condition **b** (lead guest's final intercity leg is a train) is true, select **Yunbo Hotel**.  

**Observations:**  
- In the given instance, **b = true** (high-speed train), and the correct label was **Yunbo Hotel**.  
- Conditions **a** (false, meeting at 14:00) and **d** (true, arrival at 00:20 on the day after check-in) were evaluated but **b** took precedence.  
- **e** (false, prior visit) and **f** (false, single traveler) were irrelevant here.  

**Unresolved Alternatives:**  
- The mapping between other conditions (e.g., **d**) and hotels is unclear without further examples.  
- The logic for **d** (arrival time) might influence choices in other cases, but this instance confirms **b** → **Yunbo Hotel**.  

**Guidance:** Prioritize **b** when applicable. For trips involving trains as the final leg, **Yunbo Hotel** is the required choice.
