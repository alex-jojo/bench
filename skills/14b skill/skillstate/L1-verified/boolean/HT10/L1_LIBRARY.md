# L1 Skill Library

## HT10-001



**Revised Skill:**  
When the lead guest arrives by train (**b = true**) **and** arrives at the hotel at or after 22:00 on the check-in date (**d = true**), **Hechuan Hotel** is **excluded** as incorrect. However, the correct hotel among the remaining options (**Yunbo, Songting, Qinglan**) is **uncertain** under these conditions, as cross-feedback shows exceptions (e.g., **Songting Hotel** being correct). For all other scenarios (when **b** or **d** is false), no definitive rule applies, and the correct hotel remains **unknown**.  

**Target Label:** Hechuan Hotel  
**Condition:** If **b AND d** are both true, **Hechuan Hotel is incorrect**.  
**Predicted Correctness:**  
- **Inconsistent Cases:** Hechuan Hotel is incorrect when **b AND d** are true (2 consistent cases).  
- **Uncertain Cases:** Correct hotel remains unknown when **b AND d** are true (1 case: Songting Hotel correct) or when **b OR d** is false (4 cases).  

**Limitations:**  
- The rule **only excludes Hechuan Hotel** when **b AND d** are true; it does not specify which of the other hotels is correct.  
- Cross-feedback reveals **Songting Hotel** can be correct under **b AND d**, but no pattern emerges for other hotels.  
- No rule exists for cases where **b OR d** is false, as data does not clarify preferences for **Songting, Yunbo, or Qinglan**.  

**Conclusion:** Hechuan Hotel is definitively incorrect when **b AND d** are true, but the correct hotel in such cases and for all other scenarios remains **uncertain** based on the provided data.

## HT10-002



**Revised Skill:**  
If the booking covers fewer than three consecutive nights (c is false) **or** the lead guest arrives after 22:00 on the check-in date (d is true) **and** the first meeting starts at 09:00 or later the next day (a is false), then **Qinglan Hotel is not the correct choice**.  

**Target Label:** Qinglan Hotel  
**Condition on Public Facts:**  
- (c is false) **OR** (d is true **AND** a is false)  

**Predicted Correctness:**  
- **False** for the in_bucket records (Qinglan is excluded in all three cases due to c being false in the first example and d + not a in the other two).  
- **Uncertain** for unobserved cases (e.g., when c is true, d is false, and a is true).  

**Key Evidence:**  
- The first in_bucket record had **c false** (1-night stay), which alone excludes Qinglan.  
- The second and third in_bucket records had **d true and a false**, aligning with the original rule.  
- The cross_feedback example (c true, d true, a false) also excludes Qinglan, but the correct label was not Hechuan, implying Qinglan might still be invalid in such cases.  

**Remaining Uncertainty:**  
- Cases where **c is true**, **d is false**, and **a is true** are not explicitly addressed. The original rule allows Qinglan in such scenarios, but no evidence confirms or denies this.

## HT10-003



**Skill:**  
When the lead guest's first meeting occurs before 09:00 on the day after check-in **and** the guest arrives by train (not a bus, flight, or car), **and** the guest is not visiting the city for the first time, the contract hotel is **not** "Yunbo Hotel".  

**Testable Condition:**  
If **a** (early meeting) is true, **b** (train arrival) is true, and **e** (first visit) is false, then "Yunbo Hotel" is excluded.  

**Explanation:**  
In the example, the lead guest met at 08:30 (a = true), arrived by high-speed train (b = true), and had visited the city before (e = false). These conditions trigger the rule, which excludes "Yunbo Hotel" as the correct label. The incorrect submission suggests the rule must prioritize this combination of facts to reject "Yunbo Hotel" in such scenarios.

## HT10-004



**Skill:**  
If the lead guest's first meeting occurs before 09:00 **and** it is their first visit to the city, select **Hechuan Hotel**. If not, check if the arrival time is at or after 22:00 on the check-in date **and** the trip includes at least three consecutive nights; if true, select **Yunbo Hotel**. If neither applies, check if the lead guest arrived by train (not bus/flight/car); if true, select **Qinglan Hotel**. Otherwise, default to **Songting Hotel**.  

This rule prioritizes conditions based on the sequence of facts (a, d/c, b) and maps them to hotel options while preserving unresolved alternatives when multiple rules could apply.

## HT10-005



**Skill:** When the lead guest arrives at the hotel before 22:00 on the check-in date (d is false), and the meeting starts either before or after 09:00 on the morning after check-in, select **Qinglan Hotel**. This aligns with all examples where `d = false` (arrival before 22:00) consistently maps to the correct label "Qinglan Hotel," regardless of other variables like `a`, `c`, `e`, or `f`. The pattern suggests that **d = false** is the primary condition triggering Qinglan Hotel as the default choice when other conditions (e.g., `a`, `c`, `e`, `f`) do not override it. 

**Testable Condition:**  
If the hotel arrival time is **before 22:00 on the check-in date** (d = false), and **no other conditions** (e.g., `a`, `c`, `e`, `f`) explicitly override the selection, **Qinglan Hotel** is the correct choice. A rejection would apply only if the arrival time is **at or after 22:00** (d = true) or if a higher-priority condition (e.g., `a = true` with three consecutive nights) explicitly selects another hotel.

## HT10-006



**Revised Skill:**  
The correct hotel is **Songting Hotel** when the arrival occurs at or after 22:00 on the check-in date (d = true). However, **exceptions** exist based on other conditions not fully captured in the original rule. For example, when d = true **and** the stay is for three or more consecutive nights (c = true) **and** the trip includes only the lead guest (f = false), **Hechuan Hotel** may be correct instead. This contradicts earlier assumptions and highlights gaps in the current rule.  

**Target Label:** Songting Hotel (in_bucket records)  
**Condition on Public Facts:**  
- **Primary Rule:** If **d = true**, select **Songting Hotel**.  
- **Uncertain Exceptions:** When **d = true** **and** (**c = true** **and** **f = false**) or (**b = true** **and** **e = false**), the correct hotel may differ (e.g., **Hechuan Hotel** or **Yunbo Hotel**). These exceptions are not consistently confirmed and require further data.  

**Predicted Correctness:**  
- The primary rule aligns with in_bucket examples where **d = true** and **Songting Hotel** is correct.  
- However, **counterexamples** (e.g., d = true, c = true, f = false → Hechuan Hotel) and conflicting predictions (e.g., d = true, b = true, e = false → expected Songting Hotel) indicate the rule is incomplete.  
- **Remaining Uncertainty:** The roles of **c**, **f**, and **a** (meeting time) in overriding the rule are unclear. The original conditions (b, e) may not fully determine outcomes.  

**Remaining Uncertainty:**  
- The interaction between **d**, **c**, and **f** is not fully resolved.  
- Cases where **d = true** but **c**, **a**, or **f** vary are ambiguous.  
- The original exception (b = true and e = false → Yunbo Hotel) is invalid in at least one example, suggesting the rule needs reevaluation.  
- Additional data is required to refine conditions and resolve contradictions.

## HT10-007



**Skill:**  
If the lead guest arrives by train (b is true), then the correct hotel is **Yunbo Hotel**.  

**Testable Condition:**  
When the lead guest's final intercity leg into the destination city is by train (including high-speed or conventional trains), the contract hotel required is **Yunbo Hotel**. This rule applies regardless of other factors like meeting times, arrival cutoffs, or visit history, as all three observed cases with true **b** resulted in **Yunbo Hotel** being correct.  

**Rejection Note:**  
This rule excludes other hotels (Songting, Hechuan, Qinglan) when **b** is true. If a submission contradicts this (e.g., **b** is true but a different hotel is selected), it is rejected.
