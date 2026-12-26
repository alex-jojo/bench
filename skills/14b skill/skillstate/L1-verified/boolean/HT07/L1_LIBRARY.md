# L1 Skill Library

## HT07-001



**Skill:**  
If the first meeting after check-in starts before 09:00 (a is true) **and** the lead guest arrives at the hotel before 22:00 on the check-in date (d is false), then **Hechuan Hotel is not the correct choice**.  

**Testable Condition:**  
When a is true (meeting before 09:00) **and** d is false (arrival before 22:00), the submitted label "Hechuan Hotel" is **incorrect**.  

**Rationale:**  
In both provided cases, the conditions a (true) and d (false) were met, and the submitted label "Hechuan Hotel" was marked as incorrect. This suggests that the rule excludes Hechuan Hotel under these combined conditions. Other scenarios (e.g., a false or d true) may allow Hechuan Hotel to be valid.

## HT07-002



**Testable Condition:**  
If the lead guest has visited the city before (e = false) **and** the first meeting starts strictly before 09:00 on the day after check-in (a = true), then the submitted label "Qinglan Hotel" is **incorrect**.  

**Rationale:**  
This condition combines two facts:  
- **e = false** (not a first visit)  
- **a = true** (early meeting)  

Across the provided inputs, "Qinglan Hotel" was submitted but marked incorrect in scenarios where both **e = false** and **a = true** (e.g., first and third trips). These cases share the pattern of a non-first-time visitor with an early meeting, which likely triggers a different hotel selection rule (e.g., prioritizing proximity to the meeting time or other factors). The condition excludes "Qinglan Hotel" in such cases, aligning with the feedback.  

**Counterexamples:**  
- If **e = true** (first visit) or **a = false** (meeting at/after 09:00), this rule does not apply, allowing "Qinglan Hotel" to be valid under other conditions.  
- The rule does not resolve conflicts when **e = false** and **a = true** but other facts (e.g., **d = true** or **f = true**) are present, leaving alternative rules to determine the correct label.

## HT07-003



**Skill:**  
If the lead guest arrives by train (b = true) **and** arrives at or after 22:00 on the check-in date (d = true), then the correct hotel is **not** "Songting Hotel".  

**Rationale:**  
In both observed cases where "Songting Hotel" was submitted incorrectly, the conditions **b** (train arrival) and **d** (arrival ≥22:00) were true. This pattern suggests that when both **b** and **d** are met, "Songting Hotel" is excluded as the correct choice. The rule directly links these two facts to the rejection of the submitted label, aligning with the feedback that "Songting Hotel" was incorrect in these scenarios.  

**Testable Condition:**  
If **b** is true **and** **d** is true, then the submitted label "Songting Hotel" is **incorrect**. A rejection of "Songting Hotel" under these conditions would validate the rule.

## HT07-004



**Revised Skill:**  
If the hotel arrival occurs at or after 22:00 on the check-in date (**d = true**), then **Yunbo Hotel** is **not** the correct choice.  

**Target Label:** Yunbo Hotel  
**Condition:** When **d = true**, the submitted label **"Yunbo Hotel"** is **incorrect**.  
**Predicted Correctness:**  
- For the first in_bucket example: **d = true** → Yunbo Hotel is incorrect (**expected: false**).  
- For the second in_bucket example: **d = true** → Yunbo Hotel is incorrect (**expected: false**).  

**Rationale:**  
Both examples where **d = true** (arrival at or after 22:00) resulted in **Yunbo Hotel** being marked incorrect. This suggests that **d = true** alone is sufficient to exclude Yunbo Hotel, regardless of other factors like **a** (meeting time) or **e** (first visit). The original condition (a AND d) is overly restrictive and contradicted by the second example, where **a = false** but **d = true** still led to **Yunbo Hotel** being incorrect.  

**Uncertainty:**  
- The rule **d = true → Yunbo Hotel is incorrect** aligns with the observed outcomes but lacks explicit justification for why **d** alone dictates this outcome. Other conditions (e.g., **b** or **e**) are not tested in these examples.  
- No counterexamples are provided where **d = true** and **Yunbo Hotel** is correct, so the rule remains unchallenged in this dataset.

## HT07-005



**Skill:**  
If the lead guest's intercity arrival is by train (b = true) **and** their hotel arrival occurs at or after 22:00 on the check-in date (d = true), then the contract hotel is **Hechuan Hotel**.  

**Rationale:**  
All three examples where "Hechuan Hotel" was correctly selected share:  
- **d = true** (arrival at/after 22:00 on check-in date)  
- **b = true** (intercity train as the lead guest's arrival method)  

Other factors (e.g., number of travelers, meeting times, or prior visits) vary across examples, confirming these two conditions are the critical drivers. No counterexamples exist in the provided data.

## HT07-006



**Skill:**  
If the lead guest travels alone (f is false), arrives before 22:00 on the check-in date (d is false), has a meeting starting after 09:00 (a is false), has a stay shorter than three nights (c is false), has visited the city before (e is false), and the final intercity leg is not a train (b is false), then select **Qinglan Hotel** as the default option.  

This rule applies when **none of the three conditions** (based on combinations of the facts) are met, triggering the default choice of Qinglan Hotel. The example confirms that all six facts being false leads to the correct selection of Qinglan Hotel.

## HT07-007



**Skill:** If the lead guest is not traveling alone (condition f is true), then the contract hotel is "Songting Hotel."  

**Testable Condition:** When **f** (at least two people on the trip, including the lead guest) is true, the submitted label "Songting Hotel" is correct.  

**Rejection:** If **f** is false (only the lead guest is traveling), "Songting Hotel" is not the correct label.  

**Rationale:** All four inputs where "Songting Hotel" was correctly submitted share **f = true** (2+ travelers). This aligns with the task structure's requirement that each of the six facts (a-f) occurs exactly once across the three conditions, suggesting **f** maps to "Songting Hotel" via the default or a condition. No counterexamples in the provided data violate this rule.

## HT07-008



**Revised Skill:**  
The original rule (e AND f AND c → Yunbo Hotel) is contradicted by a counterexample where e, f, and c are true but the correct label is not Yunbo. This indicates that **e, f, and c are not sufficient** to determine the label.  

**Key Uncertainties:**  
- The counterexample involves **a = true** (meeting before 09:00) and **d = true** (arrival after 22:00), but it is unclear whether these factors override e, f, and c or if another condition (e.g., **b = true** for train arrival) plays a role.  
- The correct label in the counterexample is unspecified, so the revised rule cannot definitively identify the alternative condition.  

**Target Label:** Yunbo Hotel is still the correct choice in the in_bucket records, but its selection is **not guaranteed** by e, f, and c alone.  

**Predicted Correctness:**  
- When **e, f, and c are true**, Yunbo Hotel is likely correct **unless** other conditions (e.g., a, d, or b) override it. However, the exact override logic remains **uncertain** due to limited data.  

**Conclusion:** The revised skill cannot fully resolve the conditions without additional examples clarifying how a, d, or b interact with e, f, and c.
