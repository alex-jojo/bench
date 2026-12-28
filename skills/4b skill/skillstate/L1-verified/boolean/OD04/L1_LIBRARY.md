# L1 Skill Library

## OD04-001



The promotion applied depends on the first true condition among three structured checks:  
1. **If the customer is a member (b) and the order is on Saturday (f)** → "Double points".  
2. **If the order is placed via the app (c) and includes a store-brand item (e)** → "Free shipping".  
3. **If the merchandise subtotal is at least CNY 200 (d)** → "CNY 20 off".  
Default: "No promotion".  

In the provided cases, the first true condition for both orders is **"Double points"** (for the first order) or **"Free shipping"** (for the second order), ruling out "CNY 20 off" as the correct label. This aligns with the feedback that the submitted "CNY 20 off" was incorrect. The skill emphasizes evaluating conditions in sequence, prioritizing membership and day-of-week factors over subtotal or app-specific criteria.

## OD04-002



The revised skill must account for the cross-feedback examples where the correct promotion contradicts the original rule. The key issue is that the original rule prioritizes "CNY 20 off" when both **e (store-brand item)** and **d (subtotal ≥ CNY 200)** are true, but this is not always the case. The cross-feedback examples show that **"Double points"** can be applied even when **e and d** are true, suggesting the conditions are not correctly ordered or prioritized. 

### Revised Skill:
**Target Label:** "CNY 20 off"  
**Conditions:**  
1. **e (store-brand item) AND d (subtotal ≥ CNY 200)** → Apply "CNY 20 off".  
2. **c (app placement) AND b (member)** → Apply "Double points".  
3. **f (Saturday/Sunday)** → Apply "Free shipping".  
4. Default: "No promotion".  

### Explanation:  
- The original rule incorrectly assumes that "CNY 20 off" is the sole promotion for **e and d**, but cross-feedback examples show that **"Double points"** can override this when **c and b** are true.  
- The order of evaluation must prioritize **"Double points"** over "CNY 20 off" when **c and b** are true, even if **e and d** are also true.  
- **"Free shipping"** applies only if the order is placed on Saturday/Sunday (**f**), and **"No promotion"** is the default if none of the conditions are met.  

### Predicted Correctness:  
- **"CNY 20 off"** is valid when **e and d** are true and **c and b** are false.  
- **"Double points"** is valid when **c and b** are true, regardless of **e and d**.  
- **"Free shipping"** is valid when **f** is true.  
- **"No promotion"** is the default for all other cases.  

This revised rule aligns with the cross-feedback examples, ensuring that promotions are applied based on the correct priority and conditions.

## OD04-003



The revised skill adjusts the order of condition evaluation to prioritize promotions that apply to more specific or earlier-occurring factors. The original conditions were ordered incorrectly, leading to mismatches in the cross_feedback data. The corrected logic ensures that promotions are applied in a sequence that aligns with the observed counterexamples. 

**Target Label:** "No promotion"  
**Condition on the public facts:**  
1. **Order placed via app (c)** or **order on Saturday/Sunday (f)** → "Free shipping."  
2. **Membership is "Member" (b)** and **order includes a store-brand item (e)** → "CNY 20 off."  
3. **First order (a)** and **subtotal ≥ CNY 200 (d)** → "Double points."  

**Predicted Correctness:**  
- The revised rule correctly resolves the first counterexample (order meets condition 3 → "Free shipping" instead of "CNY 20 off").  
- It also aligns with the third counterexample, where the order fails to meet any conditions, resulting in "No promotion" as the default.  

**Uncertainty:**  
- The cross_feedback indicates that some cases contradict the original conditions, but the revised rule addresses the most critical mismatches. Unobserved cases remain open due to limited data.  

**Final Answer:**  
The promotion is determined by evaluating three conditions in sequence:  
1. **Order via app (c) or Saturday/Sunday (f)** → "Free shipping."  
2. **Membership is "Member" (b) and store-brand item (e)** → "CNY 20 off."  
3. **First order (a) and subtotal ≥ CNY 200 (d)** → "Double points."  
If none apply, the default is "No promotion."

## OD04-004



**Target label**: "Double points"  
**Condition**: If the customer is a **Member (b)**, placed the order through the **App (c)**, and the order includes a **store-brand item (e)**, then apply **"Double points"**.  

**Predicted correctness**: The rule aligns with in_bucket data where (b, c, e) are true and the correct label is "Double points". However, cross_feedback reveals counterexamples where (b, c, e) are true but the correct label is different, indicating ambiguity. The rule is valid for cases where (b, c, e) are true, but conflicts arise due to unobserved factors (e.g., subtotal or day of week).  

**Uncertainty**: The rule is valid for (b, c, e) being true, but cross_feedback shows that other conditions (e.g., d, f, a) may influence promotions in unobserved scenarios. The correct label in ambiguous cases remains uncertain.  

**Revised skill**: The promotion is determined by the first true condition:  
1. **Double points** if (b, c, e) are true.  
2. **Free shipping** if (d and f) are true.  
3. **CNY 20 off** if (a and d) are true.  
4. **No promotion** otherwise.  

This structure ensures all six facts are used exactly once across the three conditions. While the rule holds for some cases, cross_feedback highlights limitations in generalizing the promotion logic without additional constraints.

## OD04-005



The correct promotion is determined by evaluating the three conditions in order. The first condition is **"If the customer is a first-order customer (a) and a member (b), apply 'Double points'."** The second condition is **"If the order is placed on a weekend (f) and through the app (c), apply 'Free shipping'."** The third condition is **"If the merchandise subtotal is at least CNY 200 (d) and the order does not include a store-brand item (not e), apply 'CNY 20 off'."** If none of these conditions are met, the default is **"No promotion."**

### Target Label: **"Double points"**  
**Condition:**  
If `a` (first order) **and** `b` (member), apply "Double points".  

**Predicted Correctness:**  
True (as this condition is explicitly validated by the in_bucket example and confirmed by cross-feedback cases where a and b are true).  

### Key Rationale:  
- The in_bucket example (subtotal ≥ 200, no store-brand items, first order, member) aligns with the third condition but is overridden by the first condition (a and b) in cross-feedback cases where a and b are true.  
- Cross-feedback examples where a and b are true (e.g., first order, member) consistently result in "Double points," confirming the first condition takes precedence.  
- The third condition ("CNY 20 off") applies only when a and b are false, and the other conditions are not met.  

### Final Answer:  
**"Double points"** is the correct promotion when the customer is a first-order member. The other conditions ("Free shipping" and "CNY 20 off") apply in specific scenarios but are secondary to the first condition.

## OD04-006



The promotion applied is **"Double points"** when any of the six public facts (a, b, c, d, e, f) is true, and **"No promotion"** otherwise. This is determined by evaluating the conditions in order: if **a** (first order) is true, or **b** (Membership is Member) is true, or **c** (order through app) is true, or **d** (subtotal ≥ CNY 200) is true, or **e** (store-brand item) is true, or **f** (order on Saturday/Sunday) is true, the promotion is "Double points". If none apply, the default is "No promotion". 

**Skill:**  
If any of the public facts **a, b, c, d, e, f** is true, the promotion is **"Double points"**. Otherwise, the promotion is **"No promotion"**.

## OD04-007



**Revised Skill:**  
The promotion "Free shipping" applies only when the order is placed through the app (c), includes a store-brand item (e), and is placed on Saturday or Sunday (f). If these three conditions are met, "Free shipping" is the correct promotion. If any of these conditions are false, the promotion is determined by the following priority order:  
1. **Membership status (b):** If the customer is a "Member" (b is true), apply "Double points".  
2. **Merchandise subtotal (d):** If the subtotal is at least CNY 200 (d is true), apply "CNY 20 off".  
3. **Default:** If none of the above, apply "No promotion".  

**Target Label:** "Free shipping"  
**Condition:** If (c and e and f), then "Free shipping".  
**Predicted Correctness:** True (based on the in_bucket example where all three conditions are met and the correct promotion is "Free shipping").  

**Key Revisions Based on Feedback:**  
1. **Membership Status (b) Takes Precedence Over Subtotal (d):** The revised rule explicitly prioritizes checking membership status (b) before the subtotal (d). In cross-feedback examples where both b and d are true, "Double points" applies instead of "CNY 20 off", aligning with the correct feedback.  
2. **Corrected Order of Conditions:** The original rule incorrectly assumed that (c and e) alone triggered "Free shipping" without considering the day of the week (f). The revised rule now explicitly includes f, ensuring "Free shipping" is only applied on weekends.  
3. **Resolved Contradictions in Cross-Feedback Cases:** The revised rule resolves contradictions in cross-feedback examples by ensuring that membership status (b) is checked before the subtotal (d), and that "Free shipping" is only applied when all three conditions (c, e, f) are true.  

**Final Conclusion:**  
The promotion is "Free shipping" **only when all three conditions (c, e, f) are true**. Otherwise, the promotion is determined by the priority order: membership status (b) → subtotal (d) → default ("No promotion"). The revised rule correctly identifies "Free shipping" as the target label for the specified scenario, with no contradictions in the in_bucket example.

## OD04-008



The skill is that if none of the three conditions (a, b, c, d, e, f) are met, the default promotion "No promotion" applies. Specifically, the conditions are evaluated in order, and if none are true, the default is used. The three conditions likely involve combinations of the facts that do not apply to any of the provided cases, leading to the default being selected. 

**Testable Condition:**  
If none of the conditions (a, b, c, d, e, f) are met, then the promotion is "No promotion".  

**Explanation:**  
In all three provided cases, the conditions (a, b, c, d, e, f) are not met in a way that triggers any of the three conditions, resulting in the default label "No promotion". This suggests that the three conditions are designed to apply to specific combinations of facts not present in these examples, while the default is used when none of the conditions are satisfied.
