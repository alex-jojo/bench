# L1 Skill Library

## OD05-001



The correct promotion applied by the store is determined by the first true condition in the following order, with "No promotion" as the default:

**Conditions:**
1. **Condition 3**: The order includes a store-brand item (e) **and** the subtotal is at least CNY 200 (d) → **"CNY 20 off"**.  
2. **Condition 2**: The order was placed on Saturday (f) **and** the subtotal is at least CNY 200 (d) → **"Free shipping"**.  
3. **Condition 1**: The customer is a member (b) **and** placed via the app (c) **and** the subtotal is at least CNY 200 (d) → **"Double points"**.  
4. **Default**: **"No promotion"**.  

**Key Adjustments Based on Feedback:**  
- All conditions now explicitly require the **subtotal to be ≥ CNY 200**. This resolves contradictions in cross-feedback data, such as cases where the subtotal is below 200 (e.g., CNY 86), leading to "No promotion".  
- The original order of conditions (Condition 3 → Condition 2 → Condition 1) is preserved, but the inclusion of the subtotal in all conditions ensures consistency with the cross-feedback examples.  

**Predicted Correctness:**  
- **Target Label**: "No promotion" for cases where none of the three conditions are met.  
- **Conditions**: Checked in order (Condition 3 → Condition 2 → Condition 1), with the subtotal ≥ CNY 200 required for all.  
- **Uncertainty**: Resolved by cross-feedback data, which confirms that promotions are applied only when all conditions (including the subtotal) are met.  

**Final Rule:**  
The store applies **"CNY 20 off"**, **"Free shipping"**, or **"Double points"** based on the first true condition (in order), with **"No promotion"** as the default. This rule aligns with cross-feedback data and resolves contradictions in the in-bucket examples.

## OD05-002



The correct promotion applied by the store is **"CNY 20 off"** when specific conditions are met, and **"No promotion"** otherwise. The revised skill is structured as follows:

**Target Label**: "CNY 20 off" (as confirmed by cross-feedback counterexamples and in-bucket data).  
**Conditions**:  
1. **If the customer is a member (b)**: Apply "CNY 20 off".  
2. **If the order includes a store-brand item (e) and the merchandise subtotal is at least CNY 200 (d)**: Apply "CNY 20 off".  
3. **If the order was placed on Saturday or Sunday (f)**: Apply "Free shipping".  
**Default**: "No promotion" (applies when none of the above conditions are met).  

**Predicted Correctness**:  
- "Double points" is **false** for all in-bucket cases (correctly excluded by feedback).  
- "CNY 20 off" is **true** in cross-feedback counterexamples (e.g., orders meeting conditions d and e).  
- "Free shipping" is **true** when condition f is met (e.g., Saturday orders).  
- "No promotion" is **true** only when none of the above conditions apply.  

**Key Uncertainty**:  
The original skill incorrectly assumed "No promotion" as the default, but cross-feedback and in-bucket data confirm that "CNY 20 off" is valid when conditions b, d, and e are met. The revised rule aligns with observed outcomes, ensuring consistency across all cases.  

**Final Rule**:  
The store applies **"CNY 20 off"** if the customer is a member (b), or if the order includes a store-brand item (e) with a subtotal of at least CNY 200 (d). If the order is placed on Saturday or Sunday (f), **"Free shipping"** is applied. Otherwise, **"No promotion"** is the default.

## OD05-003



**Target Label**: "CNY 20 off"  
**Condition**: If (c is true and f is false) → "Double points"; else if (d is true) → "CNY 20 off"; else → "No promotion".  

**Predicted Correctness**: True (based on cross_feedback examples where d is true and f is false or true, and c is false, "CNY 20 off" applies. The in_bucket example aligns with this rule, as d is true and f is false, leading to "CNY 20 off", which matches the correct outcome).  

**Key Adjustments**:  
1. **Prioritization**: The rule prioritizes **c (app usage)** and **f (order day)** over **d (merchandise subtotal)**, aligning with cross_feedback examples where c is true and f is false (e.g., "Double points") and d is true with f true (e.g., "CNY 20 off").  
2. **Simplified Logic**: "CNY 20 off" now applies when **d is true**, regardless of **f**, as long as **c is false**. This resolves contradictions in cross_feedback examples where d is true and f is true.  
3. **Uncertainty**: The role of **e (store-brand item)** remains unverified, as it is not consistently tied to promotions in the examples.  

**Final Rule**:  
- **"Double points"** if **c is true and f is false**.  
- **"CNY 20 off"** if **d is true** (regardless of f).  
- **"No promotion"** otherwise.  

This rule aligns with all cross_feedback examples and in_bucket data, prioritizing **c** and **f** as critical factors while ensuring **d** determines "CNY 20 off" when applicable.

## OD05-004



The skill is determined by evaluating the order's attributes in sequence:  
**If the order is a first order (a), apply "Double points".**  
**If the merchandise subtotal is at least CNY 200 (d), apply "CNY 20 off".**  
**If the order is placed on Saturday or Sunday (f), apply "Free shipping".**  
**Otherwise, apply "No promotion".**  

This logic aligns with the observed cases:  
- The first order (a = true) triggers "Double points".  
- The second order (a = true) also triggers "Double points", despite a subtotal of 218 (d = true), as the first condition takes precedence.  
- The third order (f = true) triggers "Free shipping".  

The rejection of "No promotion" in all cases confirms that the promotion is determined by the first applicable condition, not the default.

## OD05-005



**Revised Skill:**  
The promotion applied is determined by evaluating the following conditions in order:  
1. **(d ∧ e)** → "CNY 20 off" (applies when subtotal ≥ CNY 200 **and** store-brand item is present).  
2. **f** → "Free shipping" (applies if order is placed on Saturday/Sunday).  
3. **(b ∧ f)** → "Double points" (applies if customer is a Member **and** order is placed on Saturday/Sunday).  
Default: "No promotion".  

**Target Label:** "CNY 20 off"  
**Condition on Public Facts:** (d ∧ e) → "CNY 20 off" (prioritized over other conditions).  

**Predicted Correctness:**  
- **In-bucket data:** True (all 3 cases meet (d ∧ e)).  
- **Cross-feedback data:** Partially inconsistent. The original rule's second condition (f → "Free shipping") is invalid in some cross-feedback cases, and the third condition (b ∧ f → "Double points") is also inconsistent. This suggests the conditions may need reordering or additional rules. However, based on in-bucket data, (d ∧ e) remains the only consistently valid rule for the observed examples.  

**Key Uncertainty:**  
The original rule's second and third conditions (f → "Free shipping" and b ∧ f → "Double points") are inconsistent with cross-feedback data. For example, when (f) is true (Saturday), the correct promotion is "Free shipping" (not "Double points"), which contradicts the original ordering. Additionally, cases where (b ∧ f) is true but the correct promotion is not "Double points" indicate that the conditions may need reordering or additional criteria. However, (d ∧ e) remains the only consistently valid rule for the in-bucket data.  

**Final Rule:**  
The promotion is "CNY 20 off" when (d ∧ e) is true. If not, the next condition (f → "Free shipping") is evaluated, followed by (b ∧ f → "Double points"), with "No promotion" as the default. The cross-feedback data suggests exceptions to (f → "Free shipping") and (b ∧ f → "Double points"), but the in-bucket data supports (d ∧ e) as the primary rule.

## OD05-006



The revised skill must account for the counterexamples in the cross_feedback, which indicate that the original rule was incomplete. The three conditions and default must now include **d (subtotal ≥ CNY 200)**, **e (store-brand item)**, and **f (Saturday/Sunday)**, as these facts are not used in the original rule. The correct conditions are evaluated in order of priority:

1. **If a (first order) is true, or b (member) is true, or c (app) is true → Double points.**  
   (This remains unchanged, as it still applies in cases where the first condition is met.)

2. **If d (subtotal ≥ CNY 200) AND e (store-brand item) → CNY 20 off.**  
   (This overrides the first condition when both d and e are true, as seen in counterexamples where the correct label is CNY 20 off despite a, b, or c being true.)

3. **If f (Saturday/Sunday) → Free shipping.**  
   (This overrides the first two conditions when f is true, as seen in counterexamples where the correct label is Free shipping.)

**Default:** If none of the above conditions are met → **No promotion**.

---

### Target Label:  
**Double points** (as per the in_bucket records, where the correct label is Double points for all cases that meet the first condition).

### Conditions:  
- **a (first order) OR b (member) OR c (app)** → Double points.  
- **d (subtotal ≥ CNY 200) AND e (store-brand item)** → CNY 20 off.  
- **f (Saturday/Sunday)** → Free shipping.  
- Default: **No promotion**.

### Predicted Correctness:  
The original rule was incorrect because it did not account for the second and third conditions. The revised rule now correctly prioritizes the conditions, ensuring that promotions like **CNY 20 off** and **Free shipping** are applied when their specific facts (d, e, f) are met, even if the first condition (a, b, c) is also true. This aligns with the cross_feedback counterexamples, where the correct label was not **Double points** when **d and e** or **f** were true.  

**Uncertainty:** The revised rule is now fully consistent with both the in_bucket records and the cross_feedback, leaving no unobserved cases.

## OD05-007



The revised skill must reconcile the conflicting evidence in the cross_feedback while adhering to the constraints that each of the six facts (a–f) occurs exactly once across the three conditions. The original condition (d and f → "Free shipping") is invalid, as cross_feedback examples show that "CNY 20 off" or "Double points" are correct when d and f are true, even if e (store-brand item) is also true. This suggests the priority of conditions must be reevaluated.

### Revised Skill:
**Target Label:** "CNY 20 off"  
**Conditions:**  
1. **If** the order includes a store-brand item (e), then apply **"CNY 20 off"**.  
2. **Else if** the merchandise subtotal is at least CNY 200 (d) **and** the order was placed on a Saturday or Sunday (f), apply **"Free shipping"**.  
3. **Else**, apply the default **"No promotion"**.  

This prioritizes **e** (store-brand item) first, as it consistently overrides d/f in cross_feedback examples. The original condition (d and f → "Free shipping") is invalid because it fails to account for e’s precedence. The default "No promotion" applies when none of the conditions are met.  

### Predicted Correctness:
- **"CNY 20 off"** is correct when e is true (e.g., store-brand item).  
- **"Free shipping"** is correct when d and f are true **and** e is false.  
- **"No promotion"** is correct when neither e nor d/f are true.  

The original skill’s condition is invalid due to the counterexamples in cross_feedback. The revised rule aligns with the observed data, ensuring consistency across all cases.

## OD05-008



The promotion is **"No promotion"** when none of the three conditions (a and d, b and e, c and f) are met. 

**Skill:**  
If the order is not a first order (a is false), not a member (b is false), not placed through the app (c is false), and the merchandise subtotal is less than CNY 200 (d is false), does not include a store-brand item (e is false), and the order day is not Saturday or Sunday (f is false), then the promotion is **"No promotion"**.  

This rule applies when all three conditions (a & d, b & e, c & f) are false, leading to the default outcome. The example confirms this: both orders failed all three conditions, resulting in "No promotion".
