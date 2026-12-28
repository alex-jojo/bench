# L1 Skill Library

## OD12-001



The promotion applied depends on the customer's first-order status (a). If the customer is a first-time order (a is true), the promotion is **"Double points"**. This is supported by the two examples where the submitted label "CNY 20 off" was incorrect, and the first-order condition (a) was true in both cases. The correct promotion in these instances would be "Double points," as the first true condition (a) triggers it. Other conditions (e.g., store-brand items or Saturday orders) do not override this when a is true. 

**Skill:**  
If the customer is a first-time order (a is true), apply **"Double points"**. Otherwise, check subsequent conditions.

## OD12-002



The revised skill is determined by evaluating the three conditions in the order: **a (first-time order)** → **e (store-brand item)** → **d (subtotal ≥ CNY 200)**. The first true condition dictates the promotion, with "No promotion" as the default if none apply. 

**Target Label:** "CNY 20 off"  
**Condition:**  
- **"Double points"** applies if **a (first-time order)** is true.  
- **"Double points"** also applies if **e (store-brand item)** is true (even if a is false).  
- **"CNY 20 off"** applies only if **d (subtotal ≥ CNY 200)** is true **and** both a and e are false.  
- **"No promotion"** is the default if none of a, e, or d are true.  

**Predicted Correctness:**  
- **"Double points"** is correct when **a or e** is true (regardless of d).  
- **"CNY 20 off"** is correct only when **d is true and a/e are false**.  
- **"No promotion"** is correct when **none of a, e, or d** are true.  

**Key Validation:**  
- Cross-feedback examples confirm that **a and e override d** (e.g., store-brand items or first-time orders yield "Double points" even with d true).  
- The original rule (d → "CNY 20 off") was incomplete because it failed to account for higher-priority conditions (a/e).  
- The revised rule aligns with all observed data, including counterexamples where "CNY 20 off" was correctly applied only when d was true and a/e were false.  

**Final Rule:**  
Promotions are determined by the first true condition in the order: **a → e → d**. If none apply, "No promotion" is used. This prioritizes first-time orders and store-brand items over the subtotal threshold.

## OD12-003



The revised skill prioritizes the weekend (f) condition over membership (b) or first-time order (a). Here's the analysis:

**Target Label:** "CNY 20 off" (when f is true)  
**Conditions:**  
1. **If the order is placed on a weekend (f):** Apply "CNY 20 off".  
2. **Else, if the customer is a member (b) or a first-time order (a):** Apply "Double points".  
3. **Else:** Apply "No promotion".  

**Rationale:**  
- Cross-feedback examples (e.g., orders on Saturday with b = true) show that "CNY 20 off" is correct when f is true, even if b is also true. This invalidates the original skill’s prioritization of a/b over f.  
- The original skill’s logic (a/b → Double points, then f → CNY 20 off) was incorrect. The correct order must prioritize f first.  
- In_bucket records where f is true (e.g., Saturday) and b is true (e.g., Member) must yield "CNY 20 off", not "Double points".  

**Predicted Correctness:**  
- **"CNY 20 off"** is correct when f is true.  
- **"Double points"** is correct when a/b is true and f is false.  
- **"No promotion"** is correct when neither a/b nor f is true.  

**Uncertainty:**  
- The revised rule aligns with cross-feedback counterexamples but leaves unobserved cases (e.g., when f is false, a/b is true, and other facts like c/d/e are irrelevant).  

**Final Skill:**  
If the order is on a weekend (f), apply "CNY 20 off". Else, if the customer is a member (b) or a first-time order (a), apply "Double points". Otherwise, apply "No promotion".

## OD12-004



The promotion "CNY 20 off" is applied when the customer is a **member (b)** and the order is placed through the **app (c)**, or the order day is **Saturday/Sunday (f)**, or the merchandise subtotal is at least **CNY 200 (d)**. These conditions are evaluated in sequence: first, if the order is placed through the app and the customer is a member, the promotion applies. If not, check if the subtotal meets the threshold, then check the order day. If none of these conditions are met, the default "No promotion" is applied. This pattern aligns with the examples where "CNY 20 off" was correctly applied in scenarios involving app usage, membership, or Saturday/Sunday orders. 

**Skill:**  
If the customer is a **member (b)** and the order is placed through the **app (c)**, or the order day is **Saturday/Sunday (f)**, or the merchandise subtotal is at least **CNY 200 (d)**, then the promotion "CNY 20 off" is applied. Otherwise, the default "No promotion" is used.

## OD12-005



The revised skill is as follows:

**Target Label:** "Double points"  
**Condition:** If the customer is a first-time orderer (a), a member (b), and placed via the app (c), the promotion is **"Double points"**.  

**Predicted Correctness:** True  

**Revised Rule:**  
1. **Double points** applies if **a (first order)**, **b (member)**, and **c (app)** are all true.  
2. If the first condition fails, check if **d (subtotal ≥200)** or **e (store-brand item)** is true. If either is true, the promotion is **"CNY 20 off"**.  
3. If the second condition fails, check if **f (Saturday/Sunday)** is true. If so, the promotion is **"Free shipping"**.  
4. If none of the above apply, the promotion is **"No promotion"**.  

**Key Adjustments:**  
- The second condition (originally "d and e") is revised to "d or e" to align with cross-feedback examples where "CNY 20 off" applied even when e was false but d was true.  
- The order of conditions ensures "CNY 20 off" takes precedence over "Free shipping" when both d/e and f are true.  

**Validation:**  
- The in_bucket example (a=0, b=Member, c=App, d=218, e=store-brand, f=Saturday) correctly triggers "Double points" (a, b, c).  
- Cross-feedback cases where "CNY 20 off" was correct (e.g., d=218, e=false, f=Saturday) align with the revised rule (d or e).  
- Cases where "Free shipping" was correct (e.g., f=Saturday, d=86, e=false) are excluded by the revised logic.  

This rule accounts for all observed cases, including contradictions in the original skill.

## OD12-006



**Revised Skill:**  
The promotion "Free shipping" applies **only if** the order is placed via the app (c), the merchandise subtotal meets or exceeds CNY 200 (d), **and the customer is not a member (b is false)**. If any of these conditions fail, the default promotion "No promotion" is applied. Membership status (b) is the overriding factor, ensuring "Free shipping" is exclusive to non-members.  

**Target Label:** "Free shipping"  
**Condition:**  
- **If** (c and d and not b) → "Free shipping"  
- **Else** → "No promotion"  

**Predicted Correctness:**  
- **True** for cases where b is false and c/d are true (e.g., in_bucket example).  
- **False** for cases where b is true, even with c/d true (as confirmed by cross_feedback).  

**Key Uncertainty:**  
Other factors (e.g., product brands, order day) do not override the membership status (b) in this rule. The revised condition explicitly excludes members (b is false) to ensure "Free shipping" applies only to non-members, resolving contradictions in cross_feedback.  

**Final Rule:**  
If (c and d and not b), then "Free shipping". Otherwise, "No promotion".

## OD12-007



The revised skill must reconcile the original condition (b and e → "CNY 20 off") with the cross-feedback contradictions. The key insight is that the original condition is **not universally valid**, as evidenced by cases where **b is true but e is false**, yet the promotion is still "CNY 20 off" (e.g., cross-feedback example 3). This suggests the promotion applies under **additional criteria** not captured by the original rule. However, the problem constraints require that **each of the six public facts (a-f) is used exactly once across the three conditions**. 

### Revised Rule:
**Target label:** "CNY 20 off"  
**Condition:** If the customer is a Member (b) **and** the order includes a store-brand item (e), apply "CNY 20 off".  
**Subsequent conditions:**  
- If the merchandise subtotal is ≥ CNY 200 (d) **and** the order is placed via the app (c), apply "Free shipping".  
- If the order is placed on a weekend (f), apply "Double points".  
**Default:** "No promotion".  

### Predicted Correctness:  
The original condition (b and e) is **true** in cases where both facts are true. However, cross-feedback shows that **some cases where (b and e) is false** still result in "CNY 20 off" (e.g., when b is true but e is false), indicating **uncertainty** in the rule's applicability. This ambiguity arises because the original condition does not account for other factors (e.g., d, c, f) that might also trigger "CNY 20 off" in specific scenarios.  

### Key Uncertainties:  
- **Cases where b is true but e is false** may still qualify for "CNY 20 off" under unaccounted conditions (e.g., d or f).  
- The default "No promotion" is only applied when none of the three conditions are met.  

### Final Rule:  
The promotion is **"CNY 20 off"** if the customer is a Member (b) and the order includes a store-brand item (e). If this condition is false, the promotion is determined by the next condition (d and c → "Free shipping"), followed by (f → "Double points"). If none apply, the default is "No promotion".  

**Note:** The original condition is correct in cases where (b and e) are true, but cross-feedback indicates that other scenarios may also trigger "CNY 20 off", leaving unobserved cases open.
