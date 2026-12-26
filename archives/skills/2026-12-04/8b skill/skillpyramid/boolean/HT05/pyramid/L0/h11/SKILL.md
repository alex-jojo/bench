---
name: HT-ht05-h11
description: |
  - **Skill**: When condition `a` (meeting starts strictly before 09:00 on the day after check-in) is true, the correct hotel is **Hechuan Hotel**.
---

- **Skill**: When condition `a` (meeting starts strictly before 09:00 on the day after check-in) is true, the correct hotel is **Hechuan Hotel**.  
- **Observations**: In H11, `a` was true (meeting at 08:30), and the correct label was "Hechuan Hotel". This confirms that `a` directly maps to this hotel.  
- **Unresolved Alternatives**: If `a` were false but `c` (three consecutive nights) or `e` (first visit) were true, the selection might differ, but this case does not test those scenarios.  
- **Instance Guidance**: Prioritize `a` as the deciding factor for hotel selection when applicable.
