# L1 Skill Library

## HT03-001



**Skill:**  
If the lead guest's first meeting starts before 09:00 on the day after check-in **and** their arrival at the hotel is after 22:00 on the check-in date, **or** if the booking does not meet conditions a, b, or c (default), then **Hechuan Hotel** is **not** the correct choice.  

**Testable Condition:**  
When **a** (early meeting) and **d** (late arrival) are both true, or when **none of a, b, c** are met (default), the submitted label **Hechuan Hotel** is **incorrect**. This aligns with the observed outcomes in the examples, where **Hechuan Hotel** was submitted but marked as incorrect under these scenarios.  

**Rejection Rule:**  
The label **Hechuan Hotel** is excluded when **a** and **d** are true, or when the default applies (no conditions a–c are met).

## HT03-002



**Revised Skill:**  
The correct hotel depends on a combination of **arrival time (d)** and **whether the lead guest is visiting the city for the first time (e)**.  

- **If** the lead guest arrives **after 22:00 on the check-in date (d = true)** **and** it is their **first visit to the city (e = true)**, then **Songting Hotel** is correct.  
- **If** the lead guest arrives **after 22:00 (d = true)** **but** has **visited before (e = false)**, **Qinglan Hotel** is **not correct** (as shown in the first in_bucket record).  
- **If** arrival is **before 22:00 (d = false)**, **Qinglan Hotel** is **likely incorrect**, and other hotels (e.g., Yunbo or Hechuan) may apply depending on other factors.  

**Target Label:** Songting Hotel (based on cross_feedback where d = true and e = true).  

**Predicted Correctness:**  
- **Songting Hotel** is correct when **d = true and e = true** (as in cross_feedback examples).  
- **Qinglan Hotel** is **not correct** when **d = true and e = false** (contradicted by in_bucket data).  
- **Uncertainty** remains for cases where **d = true and e = false** or **d = false**, as no consistent pattern emerges from the data.  

**Key Ambiguity:** The interplay between **d**, **e**, and other unobserved factors (e.g., number of travelers, meeting time) is unclear. Additional data is needed to confirm whether **e** (first visit) is a decisive factor when **d** is true.

## HT03-003



**Skill:**  
If the lead guest's intercity arrival is by train (b = true) **and** the arrival time is **before** 22:00 on the check-in date (d = false), then select **Yunbo Hotel**. If the lead guest arrives **after** 22:00 (d = true) **regardless of intercity method**, select **Hechuan Hotel**. If the lead guest is on a train (b = true) **and** the stay is **at least three consecutive nights** (c = true), select **Qinglan Hotel**. Otherwise, default to **Songting Hotel**.  

**Testable Condition:**  
If the lead guest arrives by train (b = true) **and** the stay spans three or more nights (c = true), the correct hotel is **Qinglan Hotel**. This rule excludes **Songting Hotel** in such cases.  

**Rationale:**  
- In the second input, the lead guest arrives by train (b = true) with a three-night stay (c = true), so **Qinglan Hotel** should be selected, not **Songting Hotel**.  
- In the first input, arrival is after 22:00 (d = true) but not by train (b = false), so **Hechuan Hotel** applies, not **Songting Hotel**.  
- The third input matches the second but with a prior visit (e = false), which does not override the **Qinglan Hotel** rule.  

This rule aligns with the observed outcomes where **Songting Hotel** was incorrect.

## HT03-004



**Revised Skill:**  
Yunbo Hotel is incorrect if **a is true** (meeting starts before 09:00 the day after check-in) **or** the booking covers **3+ nights** with **arrival at or after 22:00** **and** the lead guest arrives by **intercity coach (not train)**.  

**Target Label:** Yunbo Hotel  
**Condition:**  
- **a is true** (meeting starts strictly before 09:00 the day after check-in)  
- **OR** (c is true AND d is true AND b is false) (3+ nights, arrival ≥22:00, arrival by coach, not train)  

**Predicted Correctness:**  
- **Yunbo Hotel is excluded** under the above conditions.  
- **Other hotels** (Songting, Hechuan, Qinglan) are **not addressed** by this rule. No conditions exist to confirm or exclude them.  

**Key Adjustments:**  
- Added **b** (intercity coach vs. train) to clarify that **Yunbo Hotel is not excluded** when **c and d** are true **but arrival is by train** (b = true).  
- Retained **a** and **(c AND d)** but restricted the latter to **b = false** (coach, not train).  

**Uncertainty:**  
- Cases where **b = true** (train) and **(c AND d)** are true are **not excluded** from Yunbo Hotel.  
- **Other hotels** (Songting, Hechuan, Qinglan) require separate rules not provided here.  
- The rule **only identifies when Yunbo is incorrect**, not which hotel is correct in its place.  

**Observations from Evidence:**  
- The **in_bucket** examples confirm Yunbo is excluded when **a is true** or **(c AND d AND b = false)**.  
- The **cross_feedback** example shows that even if **(c AND d)** is true, **Yunbo is not excluded** when **b = true** (train), aligning with the revised rule.  
- The rule **does not conflict** with the observed data but leaves other hotels unresolved.  

**Conclusion:**  
The revised rule correctly identifies scenarios where Yunbo Hotel is incorrect but does not determine alternatives. Other hotels and edge cases (e.g., train arrivals with c AND d) remain open for further analysis.

## HT03-005



**Revised Skill:**  
If the lead guest is not visiting the city for the first time (**e = false**), select **Yunbo Hotel**. If it is their first visit (**e = true**), check if the booking covers at least three consecutive nights (**c = true**). If so, select **Hechuan Hotel**. If **e = true** but **c = false**, the correct label remains uncertain.  

**Target Label:**  
- **Yunbo Hotel** (when **e = false**)  
- **Hechuan Hotel** (when **e = true** and **c = true**)  

**Predicted Correctness:**  
- **Yunbo Hotel** is confirmed as correct when **e = false** (4/4 cross_feedback examples align).  
- **Hechuan Hotel** is confirmed as correct when **e = true** and **c = true** (1/1 in_bucket example aligns).  
- Other combinations (**e = true** with **c = false** or **e = true** with **c = true** but conflicting factors like **d** or **f**) remain unresolved due to insufficient data.  

**Uncertainty:**  
The rule cannot definitively resolve cases where **e = true** but **c = false** (e.g., 2-night stays) or when **e = true** and **c = true** but other factors (e.g., **d**, **f**) conflict. These require further examples to refine.

## HT03-006



**Revised Skill:**  
If the lead guest arrives by train (b is true), has a meeting before 09:00 (a is true), and the booking includes at least three consecutive nights (c is true), select **Qinglan Hotel**. Otherwise, if the lead guest is visiting for the first time (e is true) and arrives before 22:00 on the check-in date (d is false), select **Hechuan Hotel**.  

**Target Label:** Qinglan Hotel (when a, b, and c are true) or Hechuan Hotel (when e is true and d is false).  

**Predicted Correctness:**  
- **Qinglan Hotel** is correct if a, b, and c are all true (e.g., the in_bucket example).  
- **Hechuan Hotel** is correct if e is true and d is false (e.g., the second counterexample).  
- Other conditions (e.g., a and c true but b false) may require further evaluation based on remaining facts.  

**Uncertainty:**  
The revised rule addresses the counterexamples by incorporating b (arrival method) and e/d (first visit and arrival time). However, the exact mapping of other conditions (e.g., when a and c are true but b is false and e/d are not applicable) remains unobserved and requires additional data.

## HT03-007



**Skill:**  
If the lead guest is on their first visit to the destination (e = true) **and** arrives via train (b = true), then **Songting Hotel** is the correct choice, regardless of other factors like arrival time (d), meeting schedule (a), or stay duration (c).  

**Testable Condition:**  
For any trip where **e is true** (first visit) **and** **b is true** (train arrival), the label **"Songting Hotel"** should be selected and marked as correct.  

**Counterexample Check:**  
This rule would reject cases where **e is false** (not a first visit) or **b is false** (not a train arrival), even if other conditions (e.g., d or a) are true. For example, if the lead guest is returning to the city (e = false) but arrives by train (b = true), the rule would not apply, and another hotel would be selected.  

**Unresolved Alternatives:**  
If multiple conditions (e.g., a, c, or d) are also true, the rule prioritizes **e and b** as the primary trigger for "Songting Hotel," assuming the task’s ordered conditions evaluate **e and b** before other factors. However, if the task’s three conditions explicitly prioritize a different order (e.g., a > c > d), this rule may need refinement.

## HT03-008



**Skill:**  
If the lead guest has visited the destination city before (e = false) **and** the first meeting on the day after check-in is not scheduled before 09:00 (a = false), then select **Yunbo Hotel**.  

This rule is derived from all four observations where **Yunbo Hotel** was correctly chosen. In every case:  
- The lead guest had **visited the city before** (e = false).  
- The first meeting on the day after check-in was **at or after 09:00** (a = false).  

Other conditions (e.g., arrival time, number of travelers, or transportation type) varied across cases but did not override this rule. The combination of **e = false** and **a = false** consistently maps to **Yunbo Hotel** in the provided data.  

**Testable Condition:**  
If **e = false** AND **a = false**, then **Yunbo Hotel** is correct. Rejection applies only if this condition is violated.
