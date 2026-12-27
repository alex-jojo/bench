---
name: HT-ht02-h20
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's first meeting after check-in starts strictly before 09:00 (condition **a** is true), the **Songting Hotel** is selected. This is confirmed by the example where a meeting at 08:30 triggered condition **a**, leading to the correct label "Songting Hotel".  

**Unresolved Alternatives:**  
- If **d** (hotel arrival at or after 22:00) is true, the hotel might differ, but the example shows **a** takes precedence.  
- **e** (first visit) and **f** (multiple travelers) are also true in the example but do not override **a**.  

**Instance-Specific Guidance:**  
- Always prioritize **condition a** if met, as it directly triggers the hotel selection in this case.  
- Verify **d** and **e** for other scenarios, but **a** is the first valid condition in the example.
