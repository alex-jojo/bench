---
name: HT-ht10-h11
description: |
  **Skill:** When the booking covers at least three consecutive nights (condition c is true), the hotel is \"Qinglan Hotel\".
---

**Skill:** When the booking covers at least three consecutive nights (condition c is true), the hotel is "Qinglan Hotel".  

**Observations:**  
- The trip has a **three-night stay** (c = true).  
- The lead guest is **traveling alone** (f = false).  
- The lead guest has **visited the city before** (e = false).  
- Arrival is at **20:30** (d = false).  
- The first meeting is at **09:30** (a = false).  
- The lead guest **flies in** (b = false).  

**Tested Possibility:**  
Condition c (three consecutive nights) is the first true condition, leading to "Qinglan Hotel".  

**Unresolved Alternative:**  
If condition d (arrival at or after 22:00) were true, the hotel might differ. However, the current scenario satisfies condition c, making "Qinglan Hotel" the correct choice.  

**Instance-Specific Guidance:**  
Prioritize condition c when the stay is three nights. If arrival time is before 22:00, condition d is false, and the default (untested) would apply if no other conditions are met.
