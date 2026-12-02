---
name: HT-ht10-h09
description: |
  **Skill:** When the lead guest's first meeting after check-in starts before 09:00 (condition a is true), the contract hotel is **Yunbo Hotel**.
---

**Skill:** When the lead guest's first meeting after check-in starts before 09:00 (condition a is true), the contract hotel is **Yunbo Hotel**.  

**Observations:**  
- The lead guest's first meeting is at 08:20 (before 09:00), satisfying **condition a**.  
- This triggers the selection of **Yunbo Hotel** as the contract hotel.  

**Unresolved Alternatives:**  
- If condition a is false, the next condition (b: train arrival) might apply, but this case does not require it.  
- The example confirms **Yunbo Hotel** is correct for condition a, but other conditions (e.g., b, c) may map to different hotels in other scenarios.  

**Instance-Specific Guidance:**  
- Prioritize **condition a** if the meeting time is before 09:00.  
- For other conditions (e.g., train arrival, long stay), further analysis is needed, but this case resolves via condition a.  

**Note:** This skill is based on the example provided and may not cover all edge cases.
