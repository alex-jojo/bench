---
name: HT-ht10-h18
description: |
  **Skill:** When a meeting is scheduled strictly before 09:00 on the morning after check-in (condition a is true), and the lead guest is traveling alone (f is false), the required hotel is **Yunbo Hotel**. This is confirmed by the correct feedback for instance H18, where the conditions a (meeting at 08:30) and e (first visit) are true, and the default (Songting Hotel) is not triggered.
---

**Skill:** When a meeting is scheduled strictly before 09:00 on the morning after check-in (condition a is true), and the lead guest is traveling alone (f is false), the required hotel is **Yunbo Hotel**. This is confirmed by the correct feedback for instance H18, where the conditions a (meeting at 08:30) and e (first visit) are true, and the default (Songting Hotel) is not triggered.  

**Unresolved Alternative:** If the meeting is at or after 09:00 (a false), but the intercity leg is a train (b true) and arrival is after 22:00 (d true), the hotel might differ. However, this scenario is not tested in the given data.  

**Instance-Specific Guidance:** For cases with a meeting before 09:00 and a first visit, prioritize Yunbo Hotel unless other conditions (e.g., train arrival after 22:00) apply.
