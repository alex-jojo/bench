---
name: HT-ht07-h15
description: |
  **Skill:** When the hotel arrival is at or after 22:00 on the check-in date (condition d is true), the contract hotel is **Yunbo Hotel**.
---

**Skill:** When the hotel arrival is at or after 22:00 on the check-in date (condition d is true), the contract hotel is **Yunbo Hotel**.  

**Explanation:**  
In the provided example, the lead guest arrives by coach (making condition b false), the booking covers 3 nights (condition c true), and the arrival is at 22:00 (condition d true). The first true condition evaluated is **d**, which directly maps to the selection of **Yunbo Hotel**. This indicates that **d** (arrival at or after 22:00) is the decisive factor in this case.  

**Unresolved Alternatives:**  
- If the arrival is before 22:00 (d false), the hotel selection may depend on other conditions (e.g., condition c or e/f).  
- The example does not confirm whether **d** is always the correct condition for Yunbo Hotel, but it is the only true condition in this case.  

**Instance-Specific Guidance:**  
- Prioritize **d** (arrival time) when it is true, as it overrides other conditions in this scenario.  
- If **d** is false, further evaluation of conditions **a**, **b**, or **c** may determine the hotel, but the example does not clarify these cases.
