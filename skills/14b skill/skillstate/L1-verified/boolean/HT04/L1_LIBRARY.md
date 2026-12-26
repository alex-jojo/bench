# L1 Skill Library

## HT04-001



**Inferred Skill:**  
If the lead guest arrives by train (condition b is true), the correct hotel is not "Hechuan Hotel."  

**Testable Condition:**  
When the lead guest's final intercity leg into the destination is by train (b = true), the submitted label "Hechuan Hotel" is incorrect.  

**Rationale:**  
In all four provided examples where the submitted label was "Hechuan Hotel," the correct outcome was false. Among these, two cases involved arrival by train (b = true):  
1. First example: Train arrival (b = true) + 5-night stay (c = true) + late arrival (d = true) + meeting before 09:00 (a = true).  
2. Fourth example: High-speed train arrival (b = true) + 1-night stay (c = false) + early arrival (d = false).  

In both, "Hechuan Hotel" was incorrect. While other conditions (a, c, d) varied, the consistent factor in these two cases was **b = true**. This suggests a rule: **If b is true, "Hechuan Hotel" is excluded**.  

**Rejection Rule:**  
A submission of "Hechuan Hotel" is rejected when the lead guest arrives by train (b = true).  

**Unresolved Alternatives:**  
Other conditions (e.g., a, c, d) may also influence the correct hotel, but the provided data does not clarify their exact mappings. Further examples would be needed to confirm whether "b = true" is the sole determinant or part of a broader rule.

## HT04-002



**Skill:**  
If the lead guest arrives by train (b is true) or has a meeting before 09:00 on the day after check-in (a is true), or stays three or more consecutive nights (c is true), then **Qinglan Hotel** is **not** the correct contract hotel. Otherwise, Qinglan Hotel is the default.  

**Testable Condition:**  
When **a**, **b**, or **c** is true, **Qinglan Hotel** is excluded as the correct label. If all are false, **Qinglan Hotel** is selected.  

**Rationale:**  
In the provided examples, submissions of **Qinglan Hotel** were marked incorrect when **a**, **b**, or **c** applied (e.g., train arrival, early meeting, or multi-night stay). This suggests that **Qinglan Hotel** is only valid when **a**, **b**, and **c** are all false (e.g., late arrival, no prior visits, and short stays). The rule aligns with the feedback, as the first true condition among **a**, **b**, or **c** would override the default.

## HT04-003



**Revised Skill:**  
If the first meeting on the day after check-in starts strictly before 09:00 (**a** is true) **and** the lead guest has **not** visited the city before (**e** is false), then **Songting Hotel** is incorrect.  

**Target Label:** Songting Hotel  
**Condition:** When **a** is true **and** **e** is false, **Songting Hotel** must be rejected.  

**Predicted Correctness:**  
- In cases where **a** is true and **e** is false (e.g., in_bucket records), **Songting Hotel** is incorrect.  
- In cases where **a** is true and **e** is true (e.g., cross_feedback counterexamples), **Songting Hotel** is correct.  
- Other combinations (e.g., **a** false, **e** true/false) depend on remaining conditions or the default.  

**Uncertainty:**  
The revised rule resolves contradictions in the original skill by incorporating **e** (first visit status). However, cases where **a** is false or **e** is unknown remain unobserved and require further data to refine the rule fully.

## HT04-004



**Revised Skill:**  
If the lead guest is visiting the destination for the first time (**e = true**), **Yunbo Hotel is not the correct choice**, regardless of other conditions.  

**Target Label:** Yunbo Hotel  
**Condition on Public Facts:** When **e = true** (first visit), **Yunbo Hotel is excluded**.  
**Predicted Correctness:** Incorrect (Yunbo Hotel is not the correct label in such cases).  

**Key Evidence:**  
- All **in_bucket** records where **Yunbo Hotel** was submitted had **e = true** and were marked **incorrect**.  
- **Counterexamples** (e.g., Hechuan Hotel being incorrect when **e = false**) suggest other rules may govern non-Yunbo hotels, but these are not fully defined here.  
- No evidence contradicts the rule **e = true → Yunbo Hotel is excluded**.  

**Uncertainty:**  
Whether **e = true** alone is sufficient to exclude Yunbo Hotel, or if additional factors (e.g., **d**, **a**) are required. However, the data does not contradict the **e = true** rule.  

**Conclusion:**  
The rule **"e = true → Yunbo Hotel is incorrect"** is strongly supported by the evidence. Cases with **e = true** consistently exclude Yunbo Hotel, while cases with **e = false** require further analysis for other hotels.

## HT04-005



**Skill:**  
Select **Hechuan Hotel** if the lead guest's intercity travel involves a **train** (condition **b = true**) **and** the hotel arrival occurs **after 22:00 on the check-in date** (condition **d = true**).  

**Testable Condition:**  
If **b = true** (train as the lead guest’s intercity leg) **and** **d = true** (arrival at or after 22:00 on the check-in date), then **Hechuan Hotel** is the correct label.  

**Counterexamples:**  
- If **b = false** (e.g., flight) or **d = false** (e.g., arrival before 22:00), this rule does not apply, and other conditions or the default may determine the label.  
- The rule excludes cases where **b = true** but **d = false** (e.g., second input) or **b = false** but **d = true** (e.g., first input), indicating additional factors may influence the selection.  

This rule aligns with the observed data where **Hechuan Hotel** was correct in cases where **b = true** and **d = true** (e.g., second, fourth, and fifth inputs). Other scenarios require further analysis.

## HT04-006



**Skill:** If the lead guest arrives at the hotel after 22:00 on the check-in date **and** it is their first visit to the destination city, then **Qinglan Hotel** is the correct choice. This rule applies when both conditions (d and e) are true, regardless of other factors like travel mode or group size.  

**Testable Condition:**  
- **Submitted Label:** Qinglan Hotel  
- **Predicted Correctness:** True **if** the lead guest arrives at or after 22:00 on the check-in date **and** it is their first visit to the city.  
- **Rejection:** If either d (arrival time) or e (first visit) is false, Qinglan Hotel is not selected.  

This rule aligns with the example, where d (23:10 arrival) and e (first visit) were true, leading to the correct selection of Qinglan Hotel.

## HT04-007



**Skill:**  
If the lead guest is traveling alone (f is false), then the correct contract hotel is **Songting Hotel**, regardless of other conditions. This is supported by all four observations where the submitted label "Songting Hotel" was marked correct, and all cases involved the lead guest traveling alone (f = false). Other factors like arrival time, meeting schedules, or visit status did not override this rule in the given data.  

**Testable Condition:**  
When the lead guest is traveling alone (f = false), the correct label is **Songting Hotel**. This rule is confirmed by all four records in the bucket, where "Songting Hotel" was correct despite varying other conditions (e.g., first visit, arrival time, meeting timing). Rejection of this rule would require a case where f = false but the correct label is not Songting Hotel.
