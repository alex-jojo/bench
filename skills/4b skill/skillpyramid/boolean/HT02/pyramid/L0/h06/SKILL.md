---
name: HT-ht02-h06
description: |
  The example input has the lead guest taking a high-speed train (b = true) and arriving after 22:00 (d = true). The first true condition is **b**, which triggers the hotel selection based on the lead guest's final intercity leg (train). The correct hotel is **Hechuan Hotel**, as it aligns with the train condition. The submitted \"Songting Hotel\" was incorrect, indicating the correct answer is **Hechuan Hotel**.
---

The example input has the lead guest taking a high-speed train (b = true) and arriving after 22:00 (d = true). The first true condition is **b**, which triggers the hotel selection based on the lead guest's final intercity leg (train). The correct hotel is **Hechuan Hotel**, as it aligns with the train condition. The submitted "Songting Hotel" was incorrect, indicating the correct answer is **Hechuan Hotel**.  

**Skill**:  
If the lead guest’s final intercity leg is a **train** (b = true), select **Hechuan Hotel**. If arrival is after 22:00 (d = true) and b is false, select **Qinglan Hotel**. If first visit (e = true) and no other conditions, select **Yunbo Hotel**. Default: **Songting Hotel**.  

**Unresolved Alternative**:  
If the train condition (b) is true but the hotel is not Hechuan, the mapping might depend on additional factors not specified.
