# L1 Skill Library

## HT06-001



**Revised Skill:**  
When the lead guest arrives at the hotel at or after 22:00 on the check-in date (**d = true**) **and** the intercity leg is a train (**b = true**), the correct hotel is **not** "Hechuan Hotel." This pair of conditions (**d and b**) takes precedence over other conditions like **a** (early meeting) or **e** (first visit). However, the specific hotel corresponding to **d and b** cannot be determined from the provided data, as only one example exists where this condition applies, and the submitted label ("Hechuan Hotel") was marked incorrect. Other conditions (e.g., **a = true**, **e = true**) are **not evaluated** in this case, as **d and b** take precedence.  

**Target Label:** The correct hotel under **d = true and b = true** is **unknown**, but it is **not** "Hechuan Hotel."  

**Predicted Correctness:**  
- When **d = true** and **b = true**, the submitted label **must not be "Hechuan Hotel"** to align with the observed outcome.  
- Other conditions (e.g., **a = true**, **e = true**) are **not evaluated** in this case, as **d and b** take precedence.  

**Unresolved Uncertainty:**  
The exact hotel corresponding to **d and b** cannot be determined from the given data. Additional examples are required to map this condition to a specific label.  

**Final Answer:**  
The correct hotel is **not "Hechuan Hotel"** when **d = true and b = true**, but the specific hotel remains **unknown** based on the provided data. Among the remaining options ("Songting Hotel," "Yunbo Hotel," or "Qinglan Hotel"), the correct choice cannot be determined with the current information.

## HT06-002



**Skill:**  
If the meeting starts before 09:00 on the morning after check-in **(a)** and the booking covers at least three consecutive nights **(c)**, then **Qinglan Hotel** is **not** the correct choice.  

**Testable Condition:**  
When **a = true** and **c = true**, the submitted label **Qinglan Hotel** is **incorrect**. This rule excludes Qinglan Hotel in such cases, aligning with the feedback where it was rejected for both observations.  

**Rationale:**  
In both provided examples, **a** (early meeting) and **c** (3+ nights) were true, but **Qinglan Hotel** was submitted and marked incorrect. This suggests that **a AND c** triggers a condition where Qinglan Hotel is invalid, requiring a different label (e.g., Songting, Yunbo, or Hechuan). The rule preserves unresolved alternatives (other hotels) while explicitly rejecting Qinglan under these facts.

## HT06-003



**Revised Skill:**  
When the first meeting starts strictly before 09:00 on the morning after check-in (a = true), the lead guest is visiting the city for the first time (e = true), and the lead guest’s final intercity leg is a train (b = true), then "Songting Hotel" is the correct choice. Otherwise, it is not.  

**Target Label:** "Songting Hotel"  
**Condition:** a AND e AND b  
**Predicted Correctness:**  
- True if all three conditions (a, e, b) are met.  
- False otherwise.  

**Notes:**  
- The rule aligns with the in_bucket records, where "Songting Hotel" was incorrect in all cases where at least one of a, e, or b was false.  
- The cross_feedback example where "Songting Hotel" was correct (a = true, e = true, b = true) supports the rule.  
- Cases where a, e, or b are false (e.g., late arrival, prior visit, non-train travel) result in "Songting Hotel" being incorrect.  
- Uncertainty remains about other hotels (Yunbo, Hechuan, Qinglan) due to limited data on their selection criteria.

## HT06-004



**Revised Skill:**  
When the lead guest arrives at or after 22:00 on the check-in date (**d true**), it is their first visit to the city (**e true**), and the trip includes at least two people (**f true**), **"Yunbo Hotel"** is **not** the correct choice. All three in_bucket records where **d, e, f** were true resulted in **"Yunbo Hotel"** being marked as **incorrect**. No counterexamples exist in the provided data where **d, e, f** were true and **"Yunbo Hotel"** was correct. Other factors (e.g., **a**, **b**, **c**) are not required to resolve this, as the pattern is consistent across the observed cases.  

**Target Label:** Not "Yunbo Hotel" (specific alternative hotels remain undetermined).  
**Condition:** If **d AND e AND f** are true, **"Yunbo Hotel"** is **incorrect**.  
**Predicted Correctness:** "Yunbo Hotel" is **excluded** when **d, e, f** are true.  

**Key Uncertainty:** While the rule excludes "Yunbo Hotel" under **d, e, f**, the correct alternative hotel is not specified in the data. Additional conditions (e.g., **a**, **b**, **c**) may still influence the final selection but are not resolved here.

## HT06-005



**Revised Skill:**  
If the booking covers **three consecutive nights (c is true)**, the lead guest is visiting the destination for the **first time (e is true)**, and the **hotel arrival occurs before 22:00 on the check-in date (d is false)**, then the correct contract hotel is **Hechuan Hotel**.  

**Target Label:** Hechuan Hotel  
**Condition:** When **c (three consecutive nights)** AND **e (first visit)** AND **d (arrival before 22:00)** are all true.  
**Predicted Correctness:** True (matches the two in_bucket records where this condition holds, despite variations in other factors like travel method or number of travelers).  

**Uncertainty:**  
- One in_bucket record had a prediction of **false** for Hechuan Hotel, but the expected result was **true**. This discrepancy likely reflects an earlier model error, not a flaw in the rule.  
- No counterexamples exist in the provided data to challenge the rule.  
- Other conditions (e.g., a, b, f) are not part of this rule, as they do not appear in the in_bucket examples where Hechuan Hotel is correct.  

**Key Insight:**  
The rule explicitly ties Hechuan Hotel to **three consecutive nights (c)**, **first-time visit (e)**, and **early arrival (d is false)**. Variations in unrelated factors (e.g., travel method, group size) do not invalidate the rule, as these are not part of the condition.

## HT06-006



**Skill:**  
If the lead guest arrives by train (b) and either this is their first visit (e) or there are multiple travelers (f), select **Qinglan Hotel**. If the meeting starts before 09:00 (a) and the booking covers 3 consecutive nights (c), select **Qinglan Hotel**. If the arrival time is at or after 22:00 on the check-in date (d) and the arrival is by train (b), select **Qinglan Hotel**. Otherwise, use the default hotel.  

**Testable Condition:**  
- **Qinglan Hotel** is chosen if **b AND (e OR f)** is true (train arrival with first visit or multiple travelers).  
- **Qinglan Hotel** is chosen if **a AND c** is true (early meeting and 3-night stay).  
- **Qinglan Hotel** is chosen if **d AND b** is true (late arrival by train).  

**Rejection:**  
- If none of the above conditions are met, the default hotel is selected (e.g., Songting, Yunbo, or Hechuan).  

This rule aligns with the examples where Qinglan Hotel was correctly submitted, leveraging combinations of train arrival (b), first-time visit (e), group size (f), meeting timing (a), and arrival cutoff (d).

## HT06-007



**Skill:** If the lead guest's first meeting after check-in starts before 09:00 (a is true) **and** the lead guest arrives via train (b is true) **or** this is their first visit to the city (e is true), then select **Songting Hotel**. This condition prioritizes early meetings and either train travel or first-time visits, aligning with the example where a, b, and e were true. Rejection of other labels (e.g., Qinglan, Hechuan, Yunbo) would exclude only Songting if this rule fails.

## HT06-008



**Skill:**  
If the lead guest arrives at the hotel at or after 22:00 on the scheduled check-in date (condition **d = true**) and the booking covers at least three consecutive nights (condition **c = true**), then the required hotel is **Yunbo Hotel**.  

**Testable Condition:**  
When **d = true** (arrival ≥ 22:00 on check-in date) and **c = true** (≥3 consecutive nights), the label **Yunbo Hotel** is correct.  

**Rationale:**  
Both examples in the input share **d = true** (arrival at 23:00 and 22:30) and **c = true** (3 nights). Despite differing values for **a** (meeting time) and **e** (first visit), the consistent correct label is **Yunbo Hotel**, indicating that **d** and **c** are the critical factors in this rule. Other conditions (e.g., **a** or **b**) are not required here, as **d** and **c** are sufficient to trigger the selection of **Yunbo Hotel**.  

**Rejection Note:**  
If **d = false** (arrival < 22:00) or **c = false** (<3 nights), this rule does not apply, and other conditions or the default must be evaluated.
