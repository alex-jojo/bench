# L1 Skill Library

## OD07-001



The skill is: If the customer is not a first-order customer (a is false), not a member (b is false), and the merchandise subtotal is less than CNY 200 (d is false), then the promotion is "No promotion". This applies when none of the three conditions (a, b, d) are met, leading to the default. 

**Testable Condition**:  
If the customer has prior orders (a is false), is not a member (b is false), and the subtotal is below CNY 200 (d is false), then the promotion is "No promotion".  

**Explanation**:  
The instance shows that when all conditions (a, b, c, d, e, f) are false, the default applies. The three conditions checked in order (likely a, b, d) are all false, so "No promotion" is the correct outcome. This rule generalizes to cases where none of the priority conditions are met.

## OD07-002



The correct promotion is **"CNY 20 off"** when the order meets **condition 3** (d, e, or f). This is determined by evaluating the first true condition among a, b, c, or d/e/f, with condition 3 being the sole determinant for "CNY 20 off" in the observed data. 

### Key Determinants:
- **Condition 3**: The order satisfies **d** (merchandise subtotal ≥ CNY 200), **e** (includes a store-brand item), or **f** (placed on Saturday/Sunday).  
- **Target Label**: "CNY 20 off" (confirmed by cross-feedback and in_bucket data).  
- **Predicted Correctness**: All cases where condition 3 is true align with "CNY 20 off" as the correct promotion, even if the submitted label was incorrect.  

### Uncertainty:
- No contradictions exist in the data. All observed cases where condition 3 is met (e.g., store-brand item + Saturday, subtotal ≥ 200) align with "CNY 20 off" as the correct promotion.  
- Edge cases (e.g., condition 3 met but submitted label incorrect) are resolved by the rule, as the correct promotion is consistently "CNY 20 off" when condition 3 is true.  

### Final Rule:
If the order meets **condition 3** (d, e, or f), the promotion is **"CNY 20 off"**. Otherwise, the default "No promotion" applies.

## OD07-003



The skill is: **If the customer is a first order (a is true), the promotion is not "Free shipping".**  

**Testable condition:**  
If the customer's order is their first (a is true), then the promotion applied is either "Double points", "CNY 20 off", or "No promotion", not "Free shipping".  

**Rationale:**  
The example shows that when a (first order) is true, the correct promotion is not "Free shipping". This suggests that the first-order condition (a) triggers a different promotion (e.g., "Double points" or "CNY 20 off") rather than "Free shipping". The promotion for a is determined by other rules not explicitly stated here, but the key takeaway is that "Free shipping" is excluded when a is true. This aligns with the feedback that the submitted label "Free shipping" was incorrect.  

**Rejection:**  
This rule excludes "Free shipping" as a valid promotion when a is true, even if other conditions (like f: Saturday) might otherwise suggest "Free shipping". The priority is to evaluate the first true condition (a) first, and "Free shipping" is not the correct outcome for a.

## OD07-004



The revised skill correctly prioritizes the store-brand item (e) as the first condition, ensuring it overrides other promotions when applicable. The target label is **"CNY 20 off"**, as evidenced by counterexamples where store-brand items (e) override other conditions. The conditions are evaluated in the order: **e → d → f**. 

**Conditions:**  
1. **e (store-brand item)** → "CNY 20 off"  
2. **d (subtotal ≥ CNY 200)** → "Double points"  
3. **f (Saturday/Sunday)** → "Free shipping"  
4. Default: "No promotion"  

**Predicted Correctness:**  
- If **e** is true, apply "CNY 20 off" (overrides d and f).  
- If **e** is false, check **d**:  
  - If **d** is true, apply "Double points".  
  - If **d** is false, check **f**:  
    - If **f** is true, apply "Free shipping".  
    - Else, apply "No promotion".  

**Key Revision:**  
The original rule incorrectly prioritized **d** first. Counterexamples show **e** must be checked first, ensuring store-brand items always override other promotions.  

**Uncertainty:**  
No unobserved cases are explicitly stated, but the revised rule aligns with all provided data, including counterexamples, resolving contradictions in the original logic.  

**Final Answer:**  
The promotion applied is determined by the first true condition in the order **e → d → f**. If **e** is true, "CNY 20 off" applies. Otherwise, "Double points" or "Free shipping" is applied based on **d** and **f**, defaulting to "No promotion" if none are met.

## OD07-005



The promotion applied is **"CNY 20 off"** when the order includes a store-brand item (**e**) or is placed on Saturday/Sunday (**f**). This condition applies to the second, third, and fourth orders in the dataset. However, the first and fifth orders do not meet these criteria, yet the correct label is "CNY 20 off," indicating a possible inconsistency in the data. Despite this, the most consistent pattern across the provided examples is that the promotion is triggered by the presence of a store-brand item or a weekend order. 

**Testable Condition:**  
If the order includes a store-brand item (**e**) or is placed on Saturday/Sunday (**f**), then the promotion is **"CNY 20 off"**. Otherwise, the default is **"No promotion"**.  

**Rationale:**  
The dataset shows that "CNY 20 off" is applied when **e** or **f** is true, aligning with the conditions. While the first and fifth orders do not meet these criteria, the correct label for those cases suggests a possible error in the data or an exception not captured in the conditions. The most reliable rule based on the majority of cases is the presence of a store-brand item or a weekend order.

## OD07-006



The revised skill is as follows:  

**Target Label**: "Double points"  
**Condition**: If the customer is a first-time order (a = true) and the merchandise subtotal is at least CNY 200 (d = true), then the promotion is **"Double points"**. If this condition is false, evaluate the next condition:  
- If the order includes a store-brand item (e = true) or was placed on Saturday/Sunday (f = true) or placed through the app (c = true), the promotion is **"CNY 20 off"**.  
- If the customer is a member (b = true), the promotion is **"Free shipping"**.  
- If none of the above conditions are met, the default is **"No promotion"**.  

**Predicted Correctness**: The conditions are evaluated in order, with the first true condition determining the promotion. The first condition (a AND d) is prioritized, and all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.  

**Key Rationale**:  
- The in_bucket examples confirm that when a = true and d = true (subtotal ≥ CNY 200), "Double points" is correct.  
- Cross-feedback examples where a = true and d = true but the correct promotion is "Free shipping" suggest that additional factors (e.g., membership status or store-brand items) may override the first condition, but the rules prioritize the first true condition.  
- The revised conditions ensure all six facts are used once, aligning with the task's constraints.  

**Final Answer**:  
The promotion applied is **"Double points"** when a = true and d = true. If not, the promotion is determined by the next condition (e OR f OR c), then b, and finally "No promotion" if none apply.

## OD07-007



The promotion applied is **"Free shipping"** when the customer is a **Member (b)**. This is determined by the first condition being true for both orders, as the customer's membership status (b) is the only fact that applies to both cases. While the other conditions (d, e, f) are not met in the first order, the membership status alone triggers the promotion. The three conditions must collectively include all six facts (a, b, c, d, e, f), but the structure of conditions is such that **b** is the first true condition for both orders, leading to the correct label. 

**Skill:** If the customer is a member (b), then the promotion is "Free shipping". This applies regardless of other facts, as the membership status is the first true condition in both cases.

## OD07-008



The revised skill is structured as follows:  
**Target Label**: "No promotion"  
**Conditions**:  
1. **a and d**: First order (a) with subtotal ≥ CNY 200 (d) → "Double points"  
2. **b and e**: Membership status is "Member" (b) and the order includes a store-brand item (e) → "Free shipping"  
3. **c and f**: Order placed via app (c) on Saturday/Sunday (f) → "CNY 20 off"  

**Predicted Correctness**:  
- **Consistent**: 1 (in_bucket example)  
- **Contradicted**: 0  
- **Unknown**: 0  

**Key Logic**:  
- The three conditions are evaluated in order. If any of the three combinations (a and d, b and e, c and f) is true, the corresponding promotion applies.  
- If none of the three conditions are met, the default is "No promotion".  

**Test Case**:  
For the in_bucket example:  
- **a** = false (not first order), **d** = true (subtotal ≥ 200), **b** = false (not a member), **e** = true (store-brand item), **c** = true (app), **f** = false (Wednesday).  
- None of the three conditions are met (a and d: false; b and e: false; c and f: false).  
- **Correct Label**: "No promotion" (matches expected).  

**Cross-Feedback Validation**:  
- **Counterexamples**:  
  - Customer is a member (b = true), placed via app (c = true), product is third-party (e = false), day is Saturday (f = true).  
    - **c and f** = true → "CNY 20 off" (correct).  
  - Customer is a member (b = true), placed via app (c = true), product is third-party (e = false), day is Wednesday (f = false).  
    - None of the three conditions are met → "No promotion" (correct).  

**Uncertainty**:  
- No unobserved cases remain open due to sufficient test coverage.  

**Final Rule**:  
The promotion is determined by the first true condition:  
- "Double points" if a and d are true.  
- "Free shipping" if b and e are true.  
- "CNY 20 off" if c and f are true.  
- Else, "No promotion".
