---
name: HT-ht04-h06
description: |
  **Skill Induction for Instance H06**
---

**Skill Induction for Instance H06**  
If the first meeting starts **strictly before 09:00** on the day after check-in (condition **a** is true), select **Hechuan Hotel**. This is supported by trajectory **H06**, where the meeting starts at 08:30, triggering condition **a** and confirming **Hechuan Hotel** as the correct label.  

**Unresolved Alternatives**:  
- Conditions **c** (three consecutive nights) and **d** (arrival ≥ 22:00) are also true in this case but are not evaluated since **a** is the first true condition.  
- No evidence yet links **c** or **d** to other hotels (e.g., Qinglan Hotel) or confirms the default (Songting Hotel) in cases where **a** is false.  

**Instance-Specific Guidance**:  
Prioritize condition **a** (meeting time) over **c** or **d** when selecting a hotel. If **a** is false, evaluate **c** and **d** next, then **e** or **b**. Default to **Songting Hotel** only if all conditions fail.
