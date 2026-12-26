# L1 Skill Library

## HT11-001



**Revised Skill:**  
If the lead guest arrives at the hotel **after 22:00 on the check-in date** (d = true) **and** the booking covers **at least three consecutive nights** (c = true), then **Hechuan Hotel** should be selected.  

**Target Label:** Hechuan Hotel  
**Condition:** d = true AND c = true  
**Predicted Correctness:** True (when d and c are both true)  

**Rationale:**  
- The revised rule is derived from cross_feedback examples where Hechuan was correctly selected when both **d = true** (arrival after 22:00) and **c = true** (3+ consecutive nights).  
- Contradictions in the original rule (e.g., d = true and e = true but Hechuan was correct) suggest that **c** (multi-night stays) is a critical factor.  
- In_bucket records where **c = false** (e.g., 2-night stays) and/or **d = false** (arrival before 22:00) resulted in Hechuan being incorrectly selected, aligning with the revised condition.  

**Uncertainty:**  
- Other conditions (e.g., **e** = first visit, **a** = early meeting, **b** = intercity transport) are not fully explored in the evidence.  
- The **default hotel** (when all conditions are false) remains unspecified in the dataset.  
- Cross_feedback examples where **Hechuan** was correct despite **d = false** (e.g., arrival at 19:30) suggest potential gaps in the rule, but these cases may involve untested combinations of other conditions (e.g., **e** = true or **f** = true).  

**Conclusion:**  
The revised rule prioritizes **d = true AND c = true** for selecting Hechuan Hotel, resolving contradictions in the original logic. However, further data is needed to confirm the role of other conditions (e.g., **e**, **a**, **b**) and to define the default hotel.

## HT11-002



**Skill:**  
If the lead guest's first meeting after check-in starts before 09:00 (condition **a** is true) **and** the lead guest arrives via a train (condition **b** is true), then **Qinglan Hotel** is not the correct choice. This combination of conditions (a AND b) invalidates Qinglan Hotel as the label, requiring a different option.  

**Testable Condition:**  
When **a** is true (meeting starts before 09:00) **and** **b** is true (train arrival), the submitted label **Qinglan Hotel** is **incorrect**. Rejection applies only to Qinglan Hotel in this scenario.  

**Rationale:**  
In the second observation, **a** and **b** both hold (meeting at 08:30, train arrival), yet **Qinglan Hotel** was submitted and marked incorrect. This suggests that **a AND b** triggers a rule excluding Qinglan Hotel. The first observation (where **a** is false) does not contradict this rule, as the rejection applies only when **a AND b** are true.

## HT11-003



**Skill:**  
If the lead guest is traveling alone (f is false), arrives at or after 22:00 on the check-in date (d is true), and has a stay of at least three consecutive nights (c is true), then **Songting Hotel** is **not** the correct choice.  

**Testable Condition:**  
When all three facts (f = false, d = true, c = true) are met, the correct hotel is determined by a rule excluding "Songting Hotel." This aligns with the two observed cases where submissions of "Songting Hotel" were marked incorrect.  

**Rejection Logic:**  
This condition explicitly excludes "Songting Hotel" under the specified scenario, which matches the feedback in the provided records. Other hotels (e.g., Yunbo, Hechuan, Qinglan) may be valid alternatives depending on additional unobserved conditions.

## HT11-004



**Revised Skill:**  
Yunbo Hotel is selected **only when** three conditions are met:  
1. The lead guest's first meeting starts **strictly before 09:00** on the morning after check-in (**a = true**).  
2. The hotel arrival occurs **at or after 22:00** on the check-in date (**d = true**).  
3. The lead guest arrives via **train** (high-speed or conventional) (**b = true**).  

**Target Label:** Yunbo Hotel  
**Condition:** If **a = true**, **d = true**, and **b = true**, Yunbo Hotel is **correct**. In all other cases, it is **incorrect**.  

**Predicted Correctness:**  
- Submissions meeting all three conditions (**a, d, b = true**) are **correct**.  
- Submissions with **a = true**, **d = true**, but **b = false** (e.g., flight, bus, car) are **incorrect**.  
- Cases where **a = false** or **d = false** are **not governed by this rule**.  

**Uncertainty:**  
- The rule does not address scenarios where **a = false** or **d = false** (e.g., early arrivals or late meetings).  
- Other conditions (**e, f, c**) may influence outcomes but are not explicitly tied to this rule.  

**Observation:**  
All in_bucket submissions where Yunbo Hotel was selected had **expected = false**, aligning with the rule’s exclusivity to cases where **a, d, and b = true**. No counterexamples were observed.

## HT11-005



**Skill:**  
Select **Hechuan Hotel** if **the lead guest is visiting the city for the first time (e is true)** or **the booking covers at least three consecutive nights (c is true)**.  

**Testable Condition:**  
If **e OR c** is true, then the correct label is **Hechuan Hotel**.  

**Rationale:**  
Across all provided cases where the submitted label was **Hechuan Hotel** and marked correct, the condition **e (first visit)** or **c (three consecutive nights)** was true. This pattern holds even when individual facts like **d**, **a**, or **f** varied. For example:  
- In the second input (c is false, but e is true), the label was correct.  
- In the sixth input (e is false, but c is true), the label was correct.  
- Cases where both e and c were true (e.g., first input) also aligned with the correct label.  

**Rejection:**  
If **e AND c** are both false, this rule does not apply, and the default hotel selection would be used.

## HT11-006



**Revised Skill:**  
If the booking covers at least three consecutive nights (c = true), select **Hechuan Hotel**. Otherwise, if the lead guest arrives at or after 22:00 on the check-in date (d = true), select **Yunbo Hotel**. Otherwise, if the first meeting starts strictly before 09:00 on the morning after check-in (a = true), select **Songting Hotel**. If none apply, use the default **Qinglan Hotel**.

**Target Label:**  
The target label is **Yunbo Hotel** for cases where d = true and c = false, as observed in the in_bucket records.  

**Condition on Public Facts:**  
The revised rule prioritizes three conditions in order:  
1. **c = true** (three consecutive nights) → Hechuan Hotel.  
2. **d = true** (arrival ≥ 22:00 on check-in date) → Yunbo Hotel.  
3. **a = true** (meeting starts before 09:00 next day) → Songting Hotel.  
Default: Qinglan Hotel.  

**Predicted Correctness:**  
- **Yunbo Hotel** is selected when **d = true** and **c = false**, as in the in_bucket records.  
- **Hechuan Hotel** is selected when **c = true**, overriding d = true (as seen in counterexamples).  
- **Songting Hotel** is selected when **a = true** (e.g., early meetings), though this was not tested in the provided examples.  

**Uncertainty:**  
The role of **a = true** (early meetings) and **b = true** (train travel) remains untested in the given data. The revised rule aligns with the observed in_bucket and counterexample data but requires further validation for edge cases involving **a** or **b**.
