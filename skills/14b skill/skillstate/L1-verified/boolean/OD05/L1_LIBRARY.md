# L1 Skill Library

## OD05-001



**Revised Skill:**  
The promotion "Double points" applies when the customer is a **Member** (b) and placed the order via the **App** (c). This condition takes precedence over others. If the order includes a **store-brand item** (e) **and** the merchandise subtotal is **≥ CNY 200** (d), then "CNY 20 off" applies. If the order was placed on **Saturday/Sunday** (f), "Free shipping" applies. If none of these, the default is "No promotion".  

**Target Label:** "Double points"  
**Condition on Public Facts:**  
- **Condition 1 (highest priority):** (b AND c) → "Double points"  
- **Condition 2:** (d AND e) → "CNY 20 off"  
- **Condition 3:** (f) → "Free shipping"  
- **Default:** "No promotion"  

**Predicted Correctness:**  
- For the in_bucket records, "Double points" is correct (as "CNY 20 off" was excluded).  
- Counterexamples (e.g., orders with <CNY 200 subtotal or non-member status) validate the priority of Condition 1.  
- Uncertainty remains for overlapping conditions (e.g., orders with both (b AND c) and (d AND e)), but the task structure specifies ordered conditions, so Condition 1 takes precedence.

## OD05-002



**Revised Skill:**  
The promotion "Free shipping" is applied when the order includes a store-brand item (fact **e**) and the merchandise subtotal is at least CNY 200 (fact **d**). If this condition is true, the promotion takes precedence. If **e** is false but **d** is true, the promotion "CNY 20 off" applies if the customer is a Member (**b**). If **d** is true but **b** is false, the promotion "Double points" applies if the customer has no prior orders (**a**). Otherwise, the default is "No promotion."  

**Target Label:** "Free shipping"  
**Condition on Public Facts:**  
1. If **d** (subtotal ≥ CNY 200) **AND** **e** (store-brand item) → "Free shipping"  
2. Else if **d** is true **AND** **b** (Member) → "CNY 20 off"  
3. Else if **d** is true **AND** **a** (first order) → "Double points"  
4. Else → "No promotion"  

**Predicted Correctness:**  
- For inputs where **d** and **e** are true, "Free shipping" is correct.  
- For inputs where **d** is true but **e** is false, "CNY 20 off" or "Double points" depends on **b** and **a**.  
- Uncertainty remains for cases where **d** is true but **e** is false, and **b** or **a** is ambiguous (e.g., cross_feedback example where **d**, **b** are true but correct label was "No promotion").  

**Remaining Uncertainty:**  
The interaction between **b** (membership) and **d** when **e** is false is unclear. Some cases suggest "CNY 20 off" applies, while others indicate "No promotion" is correct. Further data would clarify this conflict.

## OD05-003



**Revised Skill:**  
The promotion is determined by the following priority-based conditions:  

1. **CNY 20 off** is applied if the merchandise subtotal is ≥ CNY 200 (d).  
2. **Free shipping** is applied if the order includes a store-brand item (e) **and** was placed on a weekend (f).  
3. **Double points** is applied if the customer is a member (b) **and** has no prior orders (a).  
4. **No promotion** is applied if none of the above conditions are met.  

**Target Label:**  
The label corresponds to the first condition that is true in the prioritized order above.  

**Condition on Public Facts:**  
- **CNY 20 off**: Check if (d) is true.  
- **Free shipping**: Check if (e AND f) is true.  
- **Double points**: Check if (a AND b) is true.  
- **No promotion**: Default if all conditions fail.  

**Predicted Correctness:**  
- The revised conditions align with the observed cases where the correct promotion was **CNY 20 off** when (d) is true, even if (e AND f) or (a AND b) are also true.  
- **Inconsistencies remain** in cases where (d) is true but the correct promotion was not **CNY 20 off** (e.g., the first cross_feedback example), suggesting potential exceptions or additional hidden conditions not captured in the current public facts.  

**Uncertainties:**  
- The original condition for **CNY 20 off** (c AND d) is invalid, as confirmed by counterexamples.  
- The revised prioritization of (d) over (e AND f) or (a AND b) resolves some contradictions but may not fully align with all edge cases.  
- Additional data is needed to clarify scenarios where (d) is true but the correct promotion is not **CNY 20 off**.

## OD05-004



**Revised Skill:**  
The correct promotion is determined by evaluating the following conditions in order:  

1. **If (d AND e)**: Apply **"CNY 20 off"**.  
2. **If (f)**: Apply **"Free shipping"**.  
3. **If (a)**: Apply **"Double points"**.  
4. **Default**: **"No promotion"**.  

**Target Label for In-Bucket Records:**  
For the three in-bucket records (all with **a = true**), the correct promotions depend on other conditions:  
- In the first in-bucket record, **d = false** and **e = false**, so the condition (d AND e) fails. **f = false**, so the next condition (f) also fails. Finally, **a = true** applies, resulting in **"Double points"**.  
- In the second in-bucket record, **d = true** and **e = true**, so the first condition (d AND e) applies, resulting in **"CNY 20 off"**.  
- In the third in-bucket record, **f = true**, so the second condition (f) applies, resulting in **"Free shipping"**.  

**Predicted Correctness:**  
- For the in-bucket records, the correct promotions are **"Double points"**, **"CNY 20 off"**, and **"Free shipping"**, respectively. The submitted label **"No promotion"** was incorrect in all cases, as expected.  

**Uncertainties:**  
- The original rule prioritized **a** as the first condition, but counterexamples (e.g., cross_feedback entries where **a = true** but **d AND e** or **f** were true) show that **d AND e** and **f** take precedence.  
- No counterexamples contradict the revised conditions, but unobserved cases (e.g., **a = true**, **d = true**, **e = false**, **f = false**) would default to **"Double points"**.  

**Conclusion:**  
The revised rule aligns with all observed feedback and resolves inconsistencies in the original skill.

## OD05-005



**Revised Skill:**  
Apply **"CNY 20 off"** **if** the merchandise subtotal before discounts (excluding shipping) is at least **CNY 200 (d)** **and** the order includes a store-brand item (**e**).  

**Target Label:** "CNY 20 off"  
**Condition on Public Facts:**  
- **d** (merchandise subtotal ≥ CNY 200) is **true**  
- **e** (includes store-brand item) is **true**  

**Predicted Correctness:**  
- **True** when **d AND e** are both true (as seen in all *in_bucket* records where "CNY 20 off" was correctly applied).  
- **False** when **d OR e** is false (e.g., in *cross_feedback* records where the promotion was incorrectly applied, such as when subtotal < 200 or no store-brand item).  

**Notes:**  
- Other facts (**a, b, c, f**) do not influence this promotion.  
- The rule aligns with the data: "CNY 20 off" is consistently applied when **d AND e** are true and excluded otherwise.  
- **Uncertainty remains** about conditions for other promotions (e.g., "Double points," "Free shipping") due to limited evidence.  

**Key Example Consistency:**  
- All *in_bucket* records meet **d AND e** and were correctly labeled "CNY 20 off."  
- *Cross_feedback* records with **d OR e** false were correctly excluded from "CNY 20 off," even if other promotions were applied.

## OD05-006



The skill is: **"Double points" is applied when the customer is a first-time order (a), is a member (b), and placed the order via the app (c) — or when the merchandise subtotal is at least CNY 200 (d) — or when the order includes a store-brand item (e) or was placed on a weekend (f).**  

**Testable condition**: If **any** of the following are true:  
1. **a AND b AND c** (first-time order, member, app placement),  
2. **d** (subtotal ≥ CNY 200),  
3. **e OR f** (store-brand item or weekend order),  
then **"Double points"** is the correct promotion. If all three conditions are false, the default **"No promotion"** applies.  

**Rejection**: If the submitted label is **not** "Double points" when any of the three conditions are true, or if **"Double points"** is submitted when none of the conditions are met, the label is incorrect.  

This rule aligns with the observed cases where "Double points" was correct across varying combinations of the conditions.

## OD05-007



**Skill:**  
If the merchandise subtotal is at least CNY 200 **and** the order was placed on a weekend (Saturday or Sunday), then apply **"Free shipping"**.  

**Testable Condition:**  
When **d** (subtotal ≥ CNY 200) **and** **f** (weekend order) are both true, the label **"Free shipping"** is correct.  

**Rationale:**  
The sample input satisfies both **d** (218 CNY) and **f** (Saturday), triggering "Free shipping" as the correct promotion. Other conditions (e.g., a, b, or c) are not required for this rule. This aligns with the observed outcome and avoids conflicts with other promotions.

## OD05-008



**Skill:**  
If the customer is not a first-time order (a = false), is not a member (b = false), and placed the order via the website (c = false), then "No promotion" is applied regardless of other factors like merchandise subtotal or store-brand items. This occurs because the three conditions that would trigger promotions (e.g., membership, app usage, or specific purchase thresholds) are not met, defaulting to "No promotion."  

**Testable Condition:**  
When a = false, b = false, and c = false, the label "No promotion" is correct. This rule holds even if d (subtotal ≥ 200) or e (store-brand item) are true, as long as the three promotion-triggering conditions are unmet.
