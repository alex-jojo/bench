---
name: HT-ht06-h10
description: |
  **Skill:** When the lead guest's intercity leg is a train (condition `b = true`), the required hotel is **Qinglan Hotel**.
---

**Skill:** When the lead guest's intercity leg is a train (condition `b = true`), the required hotel is **Qinglan Hotel**.  

**Observations:**  
- In the example, `b = true` (high-speed train) and `a = false` (meeting at 14:00), so the first true condition `b` determined the selection.  
- Feedback confirms **Qinglan Hotel** is correct under these circumstances.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `d`, `c`, or `a`) may influence selection in different scenarios, but this example does not test those.  
- The mapping between conditions and hotels (e.g., `b → Qinglan`) is inferred from this single instance and may not generalize without further evidence.  

**Guidance:** Prioritize `b` as the deciding factor when applicable. Verify if other conditions (e.g., arrival time, group size) could override it in future cases.
