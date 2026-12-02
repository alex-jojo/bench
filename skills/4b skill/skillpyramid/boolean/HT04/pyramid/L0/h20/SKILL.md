---
name: HT-ht04-h20
description: |
  **Skill:**
---

**Skill:**  
If all three conditions (a, b, c) are false, the default is **Songting Hotel**. This applies when the trip involves a flight (making condition b false), the stay is only one night (making condition c false), and the lead guest arrives before 22:00 on the check-in date (making condition d false). The default is triggered when the lead guest is visiting for the first time (e = true) and the trip has only one person (f = false).  

**Evidence:**  
- The example input explicitly meets all three conditions (a, b, c) being false, leading to the default (Songting Hotel).  
- The conditions in the example align with the scenario: single traveler (f = false), first visit (e = true), flight arrival (b = false), and one-night stay (c = false).  

**Unresolved Alternatives:**  
- The default could depend on other combinations of facts (e.g., d, e, f) not explicitly tested in this case.  
- The default might vary based on additional criteria not captured in this example.  

**Instance-Specific Guidance:**  
- When a, b, c are all false, prioritize **Songting Hotel** unless other conditions (e.g., d, e, f) override it.  
- Always verify that the lead guest’s first visit (e) and trip size (f) align with the default logic.
