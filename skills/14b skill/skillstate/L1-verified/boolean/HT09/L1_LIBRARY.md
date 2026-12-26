# L1 Skill Library

## HT09-001



**Skill:**  
If the lead guest arrives at or after 22:00 on the check-in date **and** it is their first visit to the destination city, select the hotel associated with this condition. This overrides other rules unless a higher-priority condition (e.g., meeting before 09:00 or a 3-night stay) applies.  

**Testable Condition:**  
When **d = true** (arrival ≥22:00 on check-in) **and** **e = true** (first visit), the correct hotel is determined by this rule. If the submitted label does **not** match this hotel, it is incorrect.  

**Example Application:**  
In the given case, **d** and **e** are true, but the submitted label "Qinglan Hotel" was incorrect. The correct hotel would be the one linked to this condition (e.g., "Hechuan Hotel" or another option). This rule excludes Qinglan Hotel for this scenario.

## HT09-002



**Revised Skill:**  
When the hotel arrival occurs at or after 22:00 on the check-in date (d is true), **Songting Hotel** is the correct choice. This overrides other conditions. If arrival is before 22:00 (d is false), the default (Qinglan or Hechuan) applies, but **Yunbo Hotel** may be selected if the lead guest is on their first visit (e is true) and the arrival is before 22:00.  

**Target Label:** Songting Hotel (when d is true), with Yunbo Hotel as a secondary possibility under specific conditions.  

**Condition:**  
1. **Primary Condition:** d is true (arrival at/after 22:00) → **Songting Hotel**.  
2. **Secondary Condition:** e is true (first visit) AND d is false (arrival before 22:00) → **Yunbo Hotel**.  
3. **Default:** If neither applies (e.g., e is false or d is false without e being true), use **Qinglan/Hechuan** (default).  

**Predicted Correctness:**  
- **True** for cases where d is true (e.g., cross_feedback examples 1 and 2).  
- **True** for cases where e is true and d is false (e.g., in_bucket records 1–3, if Yunbo is the correct label).  
- **False** for cases where d is false and e is false (e.g., in_bucket record 4).  

**Key Adjustments:**  
- **Focus on d (arrival time):** The critical factor is arrival at/after 22:00 (d is true), which directly maps to Songting Hotel.  
- **e (first visit) is secondary:** When d is false, e being true triggers Yunbo Hotel, but this is less reliable than d.  
- **Default applies otherwise:** If neither d nor e conditions are met, Qinglan/Hechuan is used.  

**Unobserved Cases:**  
- The role of **b** (intercity transport type) or **f** (group size) is unclear and not tested in the data.  
- The original reliance on **a** (meeting time) and **c** (nights) is invalid, as counterexamples show Songting is correct even when a is false (e.g., meeting at 09:10) or c is true (3+ nights).  

**Note:** The revised rule prioritizes **d** (arrival time) as the primary decision factor, aligning with observed outcomes where d is true. **e** (first visit) is a secondary condition when d is false, but its reliability is lower due to untested edge cases.

## HT09-003



**Revised Skill:**  
When the lead guest arrives at the hotel **at or after 22:00 on the check-in date** (d = true), **Yunbo Hotel is excluded** as the correct contract hotel. This is supported by all **in_bucket** records where d = true, which incorrectly submitted "Yunbo Hotel" (expected false). However, when d = false (arrival before 22:00), **other conditions** (e.g., first visit status, travel method, or default rules) may govern the selection. For example, in **cross_feedback** records where d = false, "Yunbo Hotel" was **correct** in some cases, indicating that d = true is the only definitive exclusion rule.  

**Target Label:**  
"Yunbo Hotel" is **excluded** when d = true.  

**Condition:**  
If **d = true** (arrival at or after 22:00 on check-in date), "Yunbo Hotel" is **incorrect**.  

**Predicted Correctness:**  
- For **in_bucket** records (d = true or false): "Yunbo Hotel" is **incorrect** in all cases (as per expected outcomes).  
- For **cross_feedback** (d = false): The rule does not apply, and other factors (e.g., e, f, or default) may determine the correct hotel.  

**Uncertainty:**  
The rule only definitively excludes "Yunbo Hotel" when **d = true**. Cases where **d = false** require further conditions (not fully specified here) to determine the correct label. The **counterexample** highlights that even when d = false, other rules or defaults may lead to correct submissions (e.g., "Yunbo Hotel" in some cross_feedback cases).

## HT09-004



**Skill:**  
If the lead guest has visited the destination before (e is false) and is traveling alone (f is false), then the correct hotel is **Hechuan Hotel**.  

**Testable Condition:**  
When **e = false** (not first visit) **AND** **f = false** (traveling alone), the label **Hechuan Hotel** is correct.  

**Rationale:**  
In both provided observations, the lead guest had visited the city before (e = false) and was traveling alone (f = false), and **Hechuan Hotel** was correctly selected. This pattern aligns with the rule, even though other facts (e.g., arrival time, nights stayed) varied. Counterexamples would require cases where e or f is true, which would invalidate the rule.

## HT09-005



**Revised Skill:**  
Select **Qinglan Hotel** **only** if **all four conditions** are met:  
1. **Arrival at or after 22:00 on the check-in date** (d = true).  
2. **First visit to the city** (e = true).  
3. **Final intercity leg is a train** (b = true).  
4. **Meeting starts at or after 09:00 the day after check-in** (a = false).  

**Target Label:** Qinglan Hotel  
**Condition:** `d AND e AND b AND NOT a`  
**Predicted Correctness:**  
- **True** when all four conditions are met (e.g., in the in_bucket example).  
- **False** if any condition fails (e.g., arrival before 22:00, not a train, not a first visit, or meeting before 09:00).  

**Uncertainty:**  
1. **Default Behavior:** The rule explicitly defines when Qinglan Hotel is selected but **does not clarify how other hotels (Songting, Yunbo, Hechuan) are chosen** when Qinglan's conditions are unmet. This creates ambiguity in cases like the cross_feedback example, where Yunbo Hotel is selected but no explicit criteria govern this choice.  
2. **Role of Condition a:** The revised rule introduces `NOT a` (meeting after 09:00) to exclude cases where the meeting starts before 09:00, resolving some counterexamples. However, unobserved cases where `a = true` (e.g., meetings before 09:00) remain untested.  
3. **Unaddressed Factors:** The original task structure included six facts (a–f), but the revised rule ignores `f` (number of travelers) and implicitly assumes a default behavior. This leaves unresolved how factors like group size might influence hotel selection in cases outside Qinglan’s conditions.  

**Key Insight:**  
The revised rule aligns with the in_bucket example and explains the cross_feedback counterexample (Yunbo Hotel is selected when Qinglan’s conditions fail). However, **the lack of a defined default for other hotels** means cases where Qinglan is not chosen (e.g., Songting, Yunbo, Hechuan) remain unresolved. Additional data or rules are needed to clarify the default selection logic.

## HT09-006



**Revised Skill:**  
If the lead guest arrives at the hotel at or after 22:00 on the scheduled check-in date (**d = true**), then the correct contract hotel is **Songting Hotel**. Otherwise, the default applies.  

**Target Label:** Songting Hotel  
**Condition:** **d = true**  
**Predicted Correctness:**  
- **True** in all in_bucket records where **d = true**, regardless of other factors (e.g., **f = false** in the first in_bucket case).  
- **False** in cases where **d = false** (e.g., arrival before 22:00).  

**Uncertainties:**  
- The original rule requiring **d AND f** is invalidated by the first in_bucket case, where **d = true** and **f = false** still results in **Songting Hotel**.  
- The role of **f** (trip size) and other conditions (**a, b, c, e**) remains unclear, as they do not appear to influence the outcome in the provided data.  
- The task structure’s requirement for three conditions and a default is not fully addressed here, but the observed data strongly supports **d = true** as the sole determinant.  

**Conclusion:** The revised rule prioritizes **d = true** as the key factor for selecting **Songting Hotel**, with **f** and other conditions not observed to affect the outcome in the given examples.

## HT09-007



**Revised Skill:**  
If the lead guest is visiting the city for the first time **and** the booking covers at least three consecutive nights **and** the arrival is before 22:00 on the check-in date (i.e., **d = false**), then the correct hotel is **Yunbo Hotel**.  

**Target Label:** Yunbo Hotel  
**Condition:** e = true (first visit), c = true (≥3 nights), and d = false (arrival before 22:00 on check-in date).  
**Predicted Correctness:** True for cases meeting all three conditions; otherwise, the default applies.  

**Key Adjustments:**  
- The original skill omitted the **arrival time (d)**, which is critical. Counterexamples showed that even with e = true and c = true, **d = true** (arrival at or after 22:00) invalidates the Yunbo Hotel choice.  
- The in_bucket records (all correct) had **d = false** (arrival before 22:00), aligning with the revised condition.  
- The third counterexample (e = true, c = false, d = true) falls outside the revised condition, confirming that **c = false** invalidates the rule, as per the original rejection logic.  

**Uncertainty:**  
- The revised rule does not account for other factors like **a** (meeting time) or **b** (transport type), which may influence outcomes in unobserved cases. However, no evidence in the data contradicts the revised condition, and it resolves the observed counterexamples.
