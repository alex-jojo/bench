# L1 Skill Library

## HT08-001



**Revised Skill:**  
**Target Label:** Songting Hotel  
**Condition:**  
Evaluate the three public conditions (a, b, c) in order:  
- **a** (meeting starts before 09:00 on the morning after check-in): If true, the hotel is **Songting Hotel**.  
- **b** (final intercity leg is a train, not bus, flight, or car): If true, the hotel is **Songting Hotel**.  
- **c** (booking covers at least three consecutive nights): If true, the hotel is **Songting Hotel**.  
- **Default:** If all three are false, use the default (e.g., Qinglan Hotel).  

**Rationale:**  
- The target label is **Songting Hotel** when **a**, **b**, or **c** is true. Cross-feedback examples confirm that **Songting Hotel** is correct in cases where **a** (meeting at 08:59), **b** (train arrival), or **c** (3-night booking) applies.  
- The default (Qinglan Hotel) is used only when all three conditions are false. However, cross-feedback examples contradict this in some cases (e.g., when all three are false, the correct label is Songting, not Qinglan). This suggests the default may not always apply, but the majority of evidence supports Songting as the correct label when any of the three conditions are met.  
- Ambiguity remains for **b** (train vs. other transport), but Songting aligns with observed data in cases where **a** or **c** is true.  

**Predicted Correctness:**  
- **For in_bucket examples:**  
  - First input: **a** is true (meeting at 08:20), but the correct label is **Songting Hotel** (predicted false was incorrect).  
  - Second input: **b** is true (train), but the correct label is **Songting Hotel** (predicted false was incorrect).  
- **For cross_feedback examples:**  
  - When **a** is true (meeting at 08:59), the correct label is **Songting Hotel**.  
  - When **c** is true (3-night booking), the correct label is **Songting Hotel**.  
  - When all three are false, the default (Qinglan) is used in some cases, but this contradicts specific examples where Songting is correct.  

**Conclusion:**  
The revised skill correctly identifies **Songting Hotel** as the target label when **a**, **b**, or **c** is true. The default (Qinglan Hotel) is valid when all three conditions are false, but exceptions exist in the data. The ambiguity in **b** (train vs. other transport) is unresolved, but **Songting Hotel** aligns with observed data in most cases.

## HT08-002



The reusable skill is determined by evaluating the first true condition among the six public facts (a-f) and using it to select the hotel. When the first true condition is **c (three consecutive nights)** or **d (arrival at or after 22:00)**, the correct hotel is **not Qinglan Hotel**. This is supported by the two observations where the submitted label "Qinglan Hotel" was incorrect in both cases, and the first true conditions were c (three nights) and d (arrival after 22:00), respectively. The rule excludes Qinglan Hotel when the first true condition relates to stay duration or arrival timing.  

**Testable Condition**:  
If the first true condition among a, b, c, or d is **c (three consecutive nights)** or **d (arrival at or after 22:00)**, then the correct hotel is **not Qinglan Hotel**. This excludes Qinglan Hotel in scenarios where the stay duration or arrival time meets these criteria.

## HT08-003



The revised skill is determined by evaluating the first true condition among the public facts (a–f) in order, with the default applying if none are met. The correct hotel is selected based on the first true condition, with the following logic:

1. **Condition b (train arrival)**: If the lead guest arrives by a train (conventional or high-speed), the hotel is **Hechuan Hotel**.  
2. **Condition a (meeting before 09:00)**: If the first meeting starts strictly before 09:00 on the day after check-in, the hotel is **Yunbo Hotel**.  
3. **Condition c (3+ nights)**: If the booking covers at least three consecutive nights, the hotel is **Qinglan Hotel**.  
4. **Default**: If none of the above apply, the hotel is **Songting Hotel**.  

**Target Label**: Hechuan Hotel  
**Condition on Public Facts**:  
- **Condition b (train arrival)** is true if the lead guest arrives by train (conventional or high-speed).  
- **Condition a (meeting before 09:00)** is true if the first meeting starts strictly before 09:00 on the day after check-in.  
- **Condition c (3+ nights)** is true if the booking covers at least three consecutive nights.  
- **Default** applies if none of the above conditions are met.  

**Predicted Correctness**:  
- The rule is consistent with the in_bucket records, where the correct hotel is not Songting in all cases.  
- The rule is contradicted by cross_feedback examples where train arrival (condition b) is true but the correct hotel is not Hechuan. However, these cases involve additional factors (e.g., arrival before 22:00, meeting time, or other conditions) that may override condition b.  

**Uncertainty**:  
- The rule assumes condition b (train arrival) directly determines Hechuan Hotel, but cross_feedback examples suggest that other conditions (e.g., meeting time, arrival time, or stay duration) may override this in specific cases.  
- The rule does not explicitly account for condition d (arrival time) in the three conditions, which may affect the selection in some edge cases.  

**Final Note**: The original rule aligns with most examples, but the cross_feedback highlights the need for further refinement to handle cases where multiple conditions interact. The target label is **Hechuan Hotel** when condition b is true, but the rule remains uncertain in scenarios where conditions overlap or conflict.

## HT08-004



**Revised Skill:**  
The correct hotel is determined by the following priority conditions:  
1. **If the stay is for at least three consecutive nights (c is true)**: Hechuan Hotel is selected.  
2. **If the lead guest is visiting the city for the first time (e is true) and arrives before 22:00 on the check-in date (d is false)**: Songting Hotel is selected.  
3. **If the lead guest arrives by train (b is true) and arrives before 22:00 on the check-in date (d is false)**: Yunbo Hotel is excluded.  
4. **Default**: Qinglan Hotel is chosen when none of the above conditions apply.  

**Target Label:** Hechuan Hotel  
**Condition on Public Facts:**  
- **c is true** → **Hechuan**.  
- **e is true and d is false** → **Songting**.  
- **b is true and d is false** → **not Yunbo**.  
- **Default**: **Qinglan**.  

**Predicted Correctness:**  
- **True** for cases where **c is true** (three nights).  
- **True** for cases where **e is true and d is false** (first visit, arrival before 22:00).  
- **False** for cases where **e is true but d is true** (first visit, arrival after 22:00) or **c is false and e is true but d is true** (first visit, arrival after 22:00).  
- **Unknown** for overlapping conditions (e.g., **e is true and c is true**).  

**Key Uncertainty:**  
The original rule incorrectly prioritized **e (first visit)** over **c (three nights)** in cases where both conditions apply. Cross-feedback examples show that **c (three nights)** must take precedence over **e (first visit)** when both are true. Additionally, **e (first visit)** only applies when the arrival is before 22:00 (d is false). When the arrival is after 22:00 (d is true), **e (first visit)** does not override **c (three nights)**.  

**Final Judgment:**  
The revised rule prioritizes **c (three nights)** first, then **e (first visit) with d is false**, then **b and d is false**, and defaults to **Qinglan**. The target label **Hechuan Hotel** is valid when **c is true**, and **Songting Hotel** is valid only when **e is true and d is false**. Overlapping conditions (e.g., **e is true and c is true**) remain unresolved due to insufficient examples.

## HT08-005



The revised rule is: **Hechuan Hotel is selected if any of the conditions a, b, or d is true, and the booking covers at least three consecutive nights (condition c is true).** If none of these conditions apply, the default hotel is used. This rule addresses the discrepancies in the original skill by explicitly requiring condition c (minimum three nights) to trigger the Hechuan selection. 

**Target Label:** Hechuan Hotel  
**Condition:** (a OR b OR d) AND (c is true)  
**Predicted Correctness:** True for cases where a, b, or d is true and c is true; false otherwise.  

**Key Adjustments:**  
1. **Condition c (three nights):** The original rule failed to account for this, leading to incorrect selections in cross-feedback examples where stays were shorter.  
2. **Exclusion of invalid cases:** The revised rule ensures that only valid scenarios (with three nights and at least one of a, b, or d) trigger Hechuan.  
3. **Consistency with examples:** The in_bucket examples align with this rule, while cross-feedback counterexamples (e.g., 2-night stays, train arrivals with invalid conditions) are correctly excluded.  

**Uncertainty:** The rule remains open for cases where multiple conditions overlap or where additional factors (e.g., condition f) might influence the decision, but these are not explicitly required by the revised rule.

## HT08-006



The revised skill must account for the conditions in the correct order and resolve conflicts between the original rule and the cross-feedback examples. The key insight is that **condition a (meeting at 08:59)** is not the sole determinant when other conditions (like **f: at least two people**) are false. The original rule fails in cases where **a is true but f is false** (only one traveler), as seen in the cross-feedback examples. 

### Revised Skill:
**If condition a is true (meeting starts at 08:59), then the required hotel is Qinglan Hotel. However, this applies only if condition f (at least two people) is also true. If f is false, the hotel is determined by the next applicable condition (e.g., condition b or d).**

### Target Label:
**Qinglan Hotel**  
**Condition on Public Facts:**  
- **a** (meeting at 08:59) is true **and** **f** (at least two people) is true.  
- If **f** is false, the hotel is determined by the next applicable condition (e.g., **b** or **d**).  

### Predicted Correctness:
- **True** when **a** and **f** are both true.  
- **False** when **a** is true but **f** is false (e.g., solo traveler).  
- **Unknown** when **a** is false but other conditions (e.g., **b**, **d**) apply.  

### Key Uncertainties:
- The rule must explicitly exclude **Qinglan Hotel** when **a** is true but **f** is false.  
- The original rule assumes **f** is always true, but the cross-feedback examples show **f** can be false.  
- The default (e.g., **d** or **b**) must override **a** in cases where **f** is false.  

This revised rule aligns with the in_bucket example (where **f** is true) and resolves the cross-feedback counterexamples by explicitly linking **a** to **f** as a prerequisite for Qinglan Hotel.

## HT08-007



The reusable skill is: **If either condition a (meeting starts before 09:00 on the day after check-in) or condition c (booking covers at least three consecutive nights) is true, then the correct hotel is Songting Hotel**. 

This rule is supported by the four observations:  
- In all cases where **a** is true (e.g., 08:30 or 08:59 meetings), Songting is selected.  
- In one case where **c** is true (three-night stay), Songting is selected.  
- The rule holds even when **a** and **c** are both false (though no such case is provided in the data).  

**Testable condition**:  
If (a is true) OR (c is true), then the correct hotel is **Songting Hotel**.  
This excludes other hotels (Yunbo, Hechuan, Qinglan) when either a or c applies.
