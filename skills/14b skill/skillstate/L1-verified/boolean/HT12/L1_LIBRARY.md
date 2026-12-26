# L1 Skill Library

## HT12-001



**Skill:**  
If the lead guest arrives before 22:00 on the check-in date (d is false), the booking is for fewer than three consecutive nights (c is false), and the lead guest has visited the destination before (e is false), then the default hotel is selected, which is not **Hechuan Hotel**. Thus, submitting **Hechuan Hotel** in such cases is incorrect.  

**Testable Condition:**  
When **d is false**, **c is false**, and **e is false**, the default hotel is chosen. If the submitted label is **Hechuan Hotel**, it is **incorrect**.  

**Rationale:**  
In the first example, all three conditions (a, c, d, e, f) are false, triggering the default. Since the default excludes **Hechuan Hotel**, submitting it was incorrect. This pattern aligns with the other examples where **Hechuan Hotel** was submitted but ruled out by the default. The skill identifies scenarios where **Hechuan Hotel** is explicitly not the correct choice due to unmet conditions.

## HT12-002



**Skill:**  
If the lead guest arrives at the hotel at or after 22:00 on the scheduled check-in date (fact **d** is true), then **Qinglan Hotel** is **not** the correct choice.  

**Testable Condition:**  
When **d** is true (arrival ≥ 22:00 on check-in date), the label **"Qinglan Hotel"** is **rejected**.  

**Rationale:**  
In both provided observations, **d** was true (arrival at 22:30 and 23:00), and the submitted label **"Qinglan Hotel"** was marked incorrect. This suggests that **d** being true directly excludes Qinglan Hotel as the correct option, regardless of other factors like the number of nights (**c**) or first-time visit (**e**). The rule prioritizes **d** as a disqualifier for Qinglan Hotel.  

**Unresolved Alternatives:**  
Other conditions (e.g., **c** or **b**) might influence the choice of the correct hotel, but the feedback only confirms that **Qinglan Hotel** is invalid when **d** is true. Further data would be needed to determine which specific hotel (Songting, Yunbo, or Hechuan) applies in such cases.

## HT12-003



**Skill:**  
If the lead guest arrives at or after 22:00 on the scheduled check-in date (d is true), the correct hotel is not **Songting Hotel**.  

**Testable Condition:**  
When **d** is true (arrival at/after 22:00 on check-in date), the submitted label **Songting Hotel** is predicted to be **incorrect**.  

**Explanation:**  
All three observed cases where **d** was true (arrival after 22:00) had **Songting Hotel** submitted as incorrect. This aligns with the rule that **d** being true excludes **Songting Hotel** as the correct choice. Counterexamples (e.g., a case where **d** is true but **Songting Hotel** is correct) would invalidate this rule, but no such examples are present in the data.

## HT12-004



**Testable Condition:**  
If the meeting starts strictly before 09:00 on the morning after check-in (a = true) **and** the lead guest is visiting the destination for the first time (e = true), then the correct hotel is **Songting Hotel**. Submissions of any other label under these conditions are incorrect.  

**Rationale:**  
In the example, the lead guest’s first visit (e = true) and the meeting starting at 08:30 (a = true) triggered this rule. The submitted label "Yunbo Hotel" was incorrect, confirming that "Songting Hotel" is the correct choice for this condition. This rule aligns with the priority of conditions and the mapping of facts to hotel options.

## HT12-005



**Revised Skill:**  
The selection of the hotel depends on the following ordered conditions:  
1. **If the lead guest's arrival at the hotel is on or after 22:00 on the check-in date (condition **d** is true)**, **Qinglan Hotel** is selected.  
2. **If the first meeting starts strictly before 09:00 the day after check-in (condition **a** is true)**, **Hechuan Hotel** is selected.  
3. **Otherwise, the default is Songting Hotel.**  

**Target Label:**  
- **Qinglan Hotel** (when **d** is true).  
- **Hechuan Hotel** (when **a** is true).  
- **Songting Hotel** (default).  

**Predicted Correctness:**  
- **Qinglan Hotel** is correct in **9/13** cases where **d** is true (e.g., arrival at 00:20, 22:30, 23:10). However, **counterexamples** (e.g., arrival at 22:30 with a meeting at 09:30) show that **d** alone is insufficient to guarantee **Qinglan Hotel** as correct.  
- **Hechuan Hotel** is correct in **1/13** cases where **a** is true (the in_bucket example). However, **counterexamples** (e.g., **a** is true but **Qinglan Hotel** is correct) suggest **d** takes precedence over **a**.  
- **Songting Hotel** is the default in cases where **a** and **d** are false, but **counterexamples** (e.g., **d** is true but **Songting Hotel** is correct) indicate that **other untested conditions** (e.g., **b**, **c**, **e**, **f**) may override **d**.  

**Uncertainties:**  
- **Condition **d** (arrival ≥ 22:00) is not a definitive rule** due to counterexamples where **d** is true but **Qinglan Hotel** is incorrect.  
- **Condition **a** (meeting < 09:00) is not reliable** as a standalone rule due to **d** overriding it.  
- **Other conditions (e.g., **b**, **c**, **e**, **f**) may influence the outcome** but are not explicitly tested in the data.  
- The **default (Songting Hotel)** may not align with all unobserved cases.  

**Conclusion:**  
The current logic prioritizes **d** over **a**, but **additional conditions** (e.g., **b** for train arrivals, **c** for 3+ nights, **e** for first-time visits) are likely required to resolve ambiguities. The observed data lacks sufficient examples to fully define the interaction between all conditions.

## HT12-006



**Reusable Skill:**  
If the first meeting starts strictly before 09:00 on the morning after check-in (condition **a** is true), then **Qinglan Hotel** is the correct choice.  

**Testable Condition:**  
When the lead guest’s first meeting after check-in begins **before 09:00** (i.e., **a = true**), **Qinglan Hotel** is selected. This applies regardless of other factors like arrival time (d), number of nights (c), or mode of transport (b), as long as **a** is the first true condition evaluated.  

**Counterexample Check:**  
This rule would reject cases where **a = false** (e.g., meetings at 09:00 or later) or where **a** is overridden by a higher-priority condition (e.g., **c = true** with three nights). However, in the provided examples, **a** was the first true condition, aligning with the correct label.

## HT12-007



**Revised Skill:**  
When the lead guest's **first meeting starts before 09:00 on the day after check-in** (condition **a** is true) **and** the **arrival is after 22:00 on the check-in date** (condition **d** is true), **Songting Hotel** is selected. However, this rule is **contradicted** in some cases (e.g., arrival at 23:00 with a meeting at 08:30, but the correct label was not Songting). Other scenarios where **Songting Hotel** is correct include cases where **a is true** (e.g., arrival at 20:30 with a meeting at 08:30) or **f is true** (multiple travelers). The rule remains **uncertain** for cases where **a is false** or **d is false** but **Songting Hotel** is still correct.  

**Target Label:** Songting Hotel  
**Condition:** If **a** (meeting before 09:00) and **d** (arrival after 22:00) are both true, then **Songting Hotel** is selected. Otherwise, correctness depends on unobserved factors (e.g., **f**, **e**, or **c**).  
**Predicted Correctness:**  
- **True** when **a** and **d** are both true (e.g., arrival at 23:10 and meeting at 08:20).  
- **Uncertain** in cases where **a** or **d** is false but **Songting Hotel** is still correct (e.g., arrival at 20:30 with a meeting at 08:30).  
- **False** when **a** and **d** are both true but the correct label is not Songting (e.g., arrival at 23:00 with a meeting at 08:30).  

**Remaining Uncertainty:**  
The rule does not fully explain cases where **Songting Hotel** is correct without **a** and **d** being true (e.g., arrival at 20:40 with a meeting at 14:00). Additional conditions (e.g., **f** or **e**) may be involved but are not explicitly tested here.
