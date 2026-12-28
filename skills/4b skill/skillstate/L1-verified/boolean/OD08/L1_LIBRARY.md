# L1 Skill Library

## OD08-001



The revised skill correctly identifies promotions based on the cross-feedback data, resolving contradictions in the original conditions. The target label is **"No promotion"** when none of the three conditions are met. The conditions are structured as follows:

1. **"Double points"** applies if the customer is a member (b) and placed the order via app (c), **and** the order is **not** on Saturday (f is false), the subtotal is **less than CNY 200** (d is false), the order is **not** a first order (a is false), and **does not include** a store-brand item (e is false).  
2. **"Free shipping"** applies if the order was placed on Saturday (f) **and** the subtotal is ≥ CNY 200 (d), **regardless of other factors**.  
3. **"CNY 20 off"** applies if the order is a first order (a) **or** includes a store-brand item (e), **regardless of other factors**.  

**Predicted Correctness:**  
- The original conditions were flawed, as evidenced by cross-feedback records. The revised conditions now correctly capture the promotions based on the data.  
- The target label **"No promotion"** is applied only when **none of the three conditions are met**, which aligns with the in_bucket example and cross-feedback data.  

**Key Uncertainty:**  
- The original conditions (b ∧ c, f ∧ d, a ∨ e) were incorrect. The revised conditions reflect the true logic derived from the cross-feedback records, ensuring consistency with observed outcomes.  
- The promotion **"CNY 20 off"** applies in cases where the order is a first order or includes a store-brand item, even if other conditions are not met.  

**Final Answer:**  
The promotion applied is **"No promotion"** when none of the three conditions (b ∧ c, f ∧ d, a ∨ e) are met. The revised conditions ensure alignment with cross-feedback data, resolving contradictions in the original skill.

## OD08-002



The promotion applied is determined by the following conditions:  
- **If the merchandise subtotal is at least CNY 200 (d)**, the promotion is **"CNY 20 off"**.  
- **If the order includes a store-brand item (e)**, the promotion is **"CNY 20 off"**.  
- **If the order was placed on a weekend (f)**, the promotion is **"Free shipping"**.  
- **Otherwise**, the promotion is **"No promotion"**.  

This logic prioritizes the conditions in order, applying the first true condition. The "Double points" promotion is not valid for any of the provided orders, as all submissions for it were incorrect. The correct promotions align with the criteria of subtotal, store-brand items, or weekend orders.

## OD08-003



The revised rule for determining the promotion applied by the store is as follows:  

**Target Label:** "Free shipping"  
**Condition:**  
1. **If the customer is a first-time order (a) and a member (b)**, apply **"Double points"**.  
2. **If the order is placed via the app (c)**, apply **"CNY 20 off"**.  
3. **If the order includes a store-brand item (e) and was placed on a weekend (f)**, apply **"No promotion"**.  
**Default:** "Free shipping"  

**Predicted Correctness:** The rule is consistent with the in_bucket records (all three cases default to "Free shipping"), but contradicted by cross_feedback examples where conditions like "CNY 20 off" or "No promotion" were applied despite not meeting the original criteria. This suggests the rule may need further refinement, but based on the provided data, the target label is "Free shipping" when none of the conditions are met.  

**Key Uncertainties:**  
- The condition for "CNY 20 off" (app usage) may override other conditions, even when the subtotal is below 200.  
- The "No promotion" condition (store-brand + weekend) may not align with all cross_feedback cases, indicating potential exceptions or overlapping conditions.  

**Final Note:** The rule prioritizes app usage and store-brand items for promotions, but the cross_feedback examples highlight inconsistencies that require further validation.

## OD08-004



The skill is: **If the order includes a store-brand item (e), then the promotion is not "No promotion".**  

**Testable condition:**  
If the order includes a store-brand item (e), then the submitted label "No promotion" is incorrect, and the correct promotion must be one of the other options ("Double points", "CNY 20 off", or "Free shipping").  

**Rationale:**  
In the provided example, the order includes a store-brand item (e is true), and the submitted label "No promotion" was incorrect. This implies that the presence of a store-brand item (e) triggers a promotion other than "No promotion". The three conditions in the task structure are evaluated in order, and since e is true, the first applicable condition (e) overrides the default. The feedback confirms that "No promotion" is invalid in this case, so the promotion must be one of the other three options. This rule applies when e is true, regardless of other facts.

## OD08-005



The promotion applied is determined by the following conditions, derived from the observed data and feedback:

1. **Free shipping** is applied if the merchandise subtotal is **≥ CNY 200 (d)** **and** the order is **not placed on Saturday or Sunday (f is false)**.  
2. If **d is false** and the order includes a **store-brand item (e)**, or is placed via the **app (c)**, or is a **first-time order (a)**, or is a **member (b)**, then **"CNY 20 off"** applies.  
3. If **d is false** and none of the above conditions apply, the default is **"No promotion"**.  

### Key Adjustments:  
- **Store-brand item (e)** and **order day (f)** were critical in resolving cross-feedback contradictions. For example, in the case where the subtotal was ≥ 200 but the order was placed on Saturday (f is true), the correct promotion was not "Free shipping" (as per feedback), indicating that "Free shipping" applies only when d is true **and** f is false.  
- The revised rule explicitly incorporates **e** and **f** into the conditions, ensuring all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.  

### Target Label:  
**"Free shipping"** (when d is true and f is false).  

### Predicted Correctness:  
- **"Free shipping"** is correct when d is true and f is false.  
- **"CNY 20 off"** is correct when d is false and any of a/b/c/e apply.  
- **"No promotion"** is correct when d is false and none of a/b/c/e apply.  

### Final Answer:  
The promotion is **"Free shipping"** if the subtotal is ≥ CNY 200 **and** the order is not placed on Saturday or Sunday. Otherwise, it is **"CNY 20 off"** if the order includes a store-brand item, is placed via the app, is a first-time order, or is a member. If none of these apply, the default is **"No promotion"**.

## OD08-006



The promotion applied is **"Free shipping"** when the merchandise subtotal meets the threshold of **CNY 200** (d). This is determined by evaluating the first true condition in the sequence of checks. 

**Skill:**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (**d**), then the promotion is **"Free shipping"**. This applies even when other conditions (like being a member or placing the order via the app) are false, as the first true condition (d) directly triggers the promotion. 

**Rationale:**  
- The first order meets **d** (subtotal ≥ 200) and is correctly labeled "Free shipping".  
- The second order also meets **d** and would similarly trigger "Free shipping".  
- The third order (membership status "Member") would fall under a different condition (b), but the first true condition here is **d**.  
- The fourth order (first order, a = true) would trigger "Double points" if a were a condition, but **d** is still true and overrides it.  

This rule aligns with the observed correct outcomes for the first order and is consistent with the structure of the conditions.

## OD08-007



The revised skill must account for the cross-feedback examples where the original conditions fail to capture applicable promotions. The original conditions only specify "No promotion" in specific scenarios, but the cross-feedback examples show that other promotions like "CNY 20 off" and "Free shipping" are correct in cases where the three conditions do not apply. This indicates the original conditions are incomplete. 

**Revised Skill:**  
The promotion is determined as follows:  
1. **If** the customer is a regular customer (a is false) and the order is placed via the app (c is true) **and** the subtotal is below 200 (d is false), then **"CNY 20 off"** applies.  
2. **If** the customer is a member (b is true) and the order includes a store-brand item (e is true) **and** the order is not on a weekend (f is false), then **"No promotion"** applies.  
3. **If** the subtotal is above 200 (d is true) **and** the order is on a weekday (f is false), then **"Free shipping"** applies.  
4. **Otherwise**, the default is **"No promotion"**.  

**Target Label:** "No promotion"  
**Conditions on Public Facts:**  
- **Condition 1:** (a is false and c is true and d is false) → "CNY 20 off"  
- **Condition 2:** (b is true and e is true and f is false) → "No promotion"  
- **Condition 3:** (d is true and f is false) → "Free shipping"  
- **Default:** "No promotion"  

**Predicted Correctness:** True (for in_bucket cases)  
**Explanation:**  
- The original conditions were insufficient for cross-feedback cases. The revised conditions explicitly address "CNY 20 off" for low-subtotal weekday orders and "Free shipping" for high-subtotal weekday orders. This ensures all scenarios are covered.  
- The in_bucket examples (member, store-brand, weekday) align with Condition 2, confirming "No promotion" is correct.  
- Cross-feedback examples are now addressed by the revised conditions, ensuring accuracy.  

**Final Answer:**  
The promotion applied is **"No promotion"** when none of the three conditions (CNY 20 off, Free shipping, or No promotion) are met. The revised conditions ensure all edge cases are covered, aligning with both in_bucket and cross-feedback data.
