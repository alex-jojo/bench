

**Decision Policy:**  
If the lead guest's first meeting starts strictly before 09:00 on the day after check-in (**a = true**) **and** the booking covers at least three consecutive nights (**c = true**), select **Hechuan Hotel**.  
If the lead guest’s final intercity leg is a train (**b = true**) **and** the hotel arrival occurs at or after 22:00 on the check-in date (**d = true**), select **Qinglan Hotel**.  
If the lead guest has visited the city before (**e = false**) **and** at least two people are on the trip (**f = true**), select **Yunbo Hotel**.  
Otherwise, select **Songting Hotel**.  

**Rationale:**  
- **Conditions 1–3** use all six facts (**a, c, b, d, e, f**) exactly once.  
- **Hechuan Hotel** aligns with examples where **a = true** and **c = true** (e.g., HT01-004).  
- **Qinglan Hotel** matches cases with **b = true** and **d = true** (e.g., HT01-005).  
- **Yunbo Hotel** corresponds to **e = false** and **f = true** (e.g., HT01-006).  
- **Songting Hotel** is the default, covering scenarios not addressed by the above conditions.  

**Uncertainty:**  
- The policy assumes **Songting Hotel** is correct when none of the conditions apply, but no direct evidence confirms this.  
- Overlapping conditions (e.g., **a = true** with **b = true**) are resolved by prioritizing the first matching condition.