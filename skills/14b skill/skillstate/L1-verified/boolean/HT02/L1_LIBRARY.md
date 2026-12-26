# L1 Skill Library

## HT02-001



**Skill:**  
If the lead guest arrives by train (b = true) **AND** the booking covers at least three consecutive nights (c = true), then select **Yunbo Hotel**. This rule overrides the default unless contradicted by a higher-priority condition.  

**Testable Condition:**  
When **b AND c** are both true, the correct label is **Yunbo Hotel** (not Hechuan Hotel). This explains the incorrect submission in the example, as the conditions (b and c) apply but the submitted label was Hechuan Hotel instead of Yunbo Hotel.  

**Rejection Logic:**  
If the submitted label is **Hechuan Hotel** and **b AND c** are true, the submission is incorrect. This rule aligns with the provided feedback, where the correct label was not Hechuan Hotel under these conditions.

## HT02-002



**Revised Skill:**  
The correct label is **Qinglan Hotel** **only** if the lead guest's hotel arrival date and time is **at or after 22:00 on the scheduled check-in date** (fact **d** is true). If the arrival is **before 22:00** (d is false), **Qinglan Hotel is not the correct label**.  

**Target Label:**  
The submitted label shared by the in_bucket records is **Qinglan Hotel**, but all were marked **incorrect** (expected: false). This aligns with the revised rule, as all in_bucket records had **d = false** (arrival before 22:00).  

**Condition on Public Facts:**  
- **If d is true** (arrival at/after 22:00 on check-in date), **Qinglan Hotel is correct**.  
- **If d is false** (arrival before 22:00), **Qinglan Hotel is incorrect**.  

**Predicted Correctness:**  
- For in_bucket records: **Qinglan Hotel is incorrect** (d = false).  
- For cross_feedback counterexample: **Qinglan Hotel is correct** (d = true).  

**Remaining Uncertainty:**  
The rule is fully supported by the provided evidence (in_bucket and cross_feedback). No other facts (**a, b, c, e, f**) appear to influence the outcome. The condition is **deterministic** based on **d** alone.  

**Key Insight:**  
The counterexample and in_bucket records both confirm that **d** (arrival time relative to 22:00) is the sole determining factor for **Qinglan Hotel**. No other combinations of facts (e.g., **a, c, b**) override this rule in the given data.

## HT02-003



**Reusable Skill:**  
When selecting the contract hotel, prioritize the following conditions in order:  
1. **If the first meeting starts strictly before 09:00 on the morning after check-in (a = true)**, choose **Qinglan Hotel**.  
2. **If the lead guest arrives by train (intercity leg via train, b = true)**, choose **Yunbo Hotel**.  
3. **If the booking covers at least three consecutive nights (c = true)**, choose **Hechuan Hotel**.  
4. **Otherwise, default to Songting Hotel**.  

**Testable Condition:**  
- **Submitted Label:** "Songting Hotel" is correct **only when** none of a, b, or c apply. If a, b, or c are true, the label is incorrect.  
- **Rejection Rule:** "Songting Hotel" is excluded if a, b, or c are true.  

**Example Validation:**  
- In cases where **a = true** (e.g., meeting at 08:45), **Qinglan Hotel** is correct.  
- When **b = true** (e.g., high-speed train arrival), **Yunbo Hotel** is correct.  
- When **c = true** (e.g., 3+ consecutive nights), **Hechuan Hotel** is correct.  
- If all three (a, b, c) are false, **Songting Hotel** is the fallback.

## HT02-004



**Reusable Skill:**  
If the lead guest's first visit to the city (e is true) **and** the booking covers at least three consecutive nights (c is true), **or** the lead guest uses a train (b is true) **and** arrives after 22:00 (d is true), select **Hechuan Hotel**. Otherwise, if the lead guest's first visit (e is true) **and** the party includes at least two people (f is true), select **Hechuan Hotel**. If none of these apply, use the default.  

**Testable Condition:**  
- **When** (e AND c) OR (b AND d) OR (e AND f) **is true**, submit **Hechuan Hotel**.  
- **Rejection:** If the submitted label is not **Hechuan Hotel** when any of these conditions are met.  

This rule aligns with the examples where **Hechuan Hotel** is correct, covering scenarios with early check-ins (a), train travel (b), first visits (e), and multi-night stays (c). The overlapping conditions ensure coverage of all cases where **Hechuan Hotel** is the correct choice.

## HT02-005



**Testable Condition:**  
If the meeting starts strictly before 09:00 on the morning after the check-in date **(a is true)** **AND** the booking covers at least three consecutive nights **(c is true)**, then **Qinglan Hotel** is the correct choice.  

**Rationale:**  
All four cases share:  
- **a = true** (meetings start before 09:00 on the day after check-in).  
- **c = true** (3+ consecutive nights booked).  
- **e = false** (lead guest has visited the city before).  

While other factors like **d** (arrival time relative to 22:00) and **b** (intercity transport type) vary, the consistent triggers for **Qinglan Hotel** are **a** and **c**. The default (if all conditions fail) is not explicitly tested here, but **a** and **c** being true in all correct submissions strongly aligns with the rule.  

**Rejection Note:**  
If **a** is false (meeting starts at or after 09:00) **OR** **c** is false (fewer than 3 nights), **Qinglan Hotel** is not guaranteed to be correct.

## HT02-006



**Revised Skill:**  
If the lead guest's first meeting after check-in starts strictly before 09:00 (a is true) **and** the hotel arrival occurs at or after 22:00 on the check-in date (d is true) **and** this is the lead guest's first visit to the destination city (e is true), then **Songting Hotel** is the correct choice.  

**Target Label:** Songting Hotel  
**Condition:** a (meeting before 09:00) AND d (arrival ≥ 22:00 on check-in date) AND e (first visit)  
**Predicted Correctness:** True when all three conditions hold.  

**Key Insights:**  
- The original skill omitted **e (first visit)**, which differentiates the in_bucket examples (e = true, Songting correct) from cross_feedback counterexamples (e = false, Qinglan correct).  
- Counterexamples confirm that **e** is critical: when e is false, even with a and d true, Songting is not the correct choice.  
- Other factors like group size (f) or stay duration (c) are not decisive in the observed cases.  

**Uncertainty:**  
- The role of **c (three-night stays)** in cross_feedback counterexamples remains unexplored, as the revised condition focuses on a, d, and e.  
- Whether **e** alone or in combination with other factors (e.g., c) influences the outcome requires further data.  

**Observation:**  
The counterexample in the cross_feedback (arrival at 00:20 the day after check-in, e = true, a = true, d = true) contradicts the revised condition, suggesting that **e** may not be sufficient or that **d** was misinterpreted (arrival on the day after check-in might not satisfy d). This highlights a potential flaw in the revised condition's interpretation of **d** or the need to include additional factors like **c** or **f**. Without further data, the revised rule remains valid for the in_bucket cases but uncertain for edge cases.
