# L1 Skill Library

## OD06-001



The skill is: **"CNY 20 off" is not applicable when the order was not placed via the app (c is false).**  

**Testable condition:** If the order was placed through the website (c = false), then the label "CNY 20 off" is incorrect. This aligns with all three observations, where the order channel was "Website" (c = false), and the submitted label "CNY 20 off" was marked as incorrect. The promotion likely requires app-based orders (c = true) to trigger, which is absent in all cases. Rejection of "CNY 20 off" in these instances is consistent with this rule.

## OD06-002



**Revised Skill:**  
The label "Double points" is correct **only when** the customer is a **Member** (b) **and** the order was placed via the **App** (c) **and** the merchandise subtotal is at least **CNY 200** (d). However, **evidence conflicts** this rule:  
- In one cross_feedback case, the order had **b = true, c = false, d = false, e = true**, yet the correct label was "Double points" (contradicting the original condition).  
- In another cross_feedback case, **b = true, c = false, d = true, e = true**, the correct label was "Free shipping" (not contradicting the original condition).  
- The in_bucket examples align with the original condition when **e = false** but **conflict** when **e = true** (e.g., "Double points" was expected false despite meeting **b = true, e = true**).  

**Target Label:** "Double points"  
**Condition:** b (Member) AND c (App) AND d (subtotal ≥ CNY 200)  
**Predicted Correctness:** **Uncertain** due to:  
- A **direct contradiction** from a cross_feedback case where "Double points" was correct despite **c = false** and **d = false** (but **e = true**).  
- The original condition may be **overridden or modified** by **e** (store-brand item), though this is not explicitly defined.  
- No clear rule links **e** to promotion eligibility, leaving the role of **e** ambiguous.  

**Remaining Uncertainty:**  
- Whether **e** replaces **c** or **d** in the "Double points" condition.  
- Whether the cross_feedback case with **e = true** and correct "Double points" is an **exception** or reflects a **broader rule**.  
- The original condition (b AND c AND d) remains **plausible** but **unconfirmed** due to conflicting evidence.

## OD06-003



**Skill:**  
If the customer is a member (b) and this is their first order (a), the promotion is "Double points".  

**Testable Condition:**  
When **a (first order)** and **b (member)** are both true, the correct promotion is **"Double points"**, not "Free shipping". This overrides other conditions (e.g., app usage, subtotal, or store-brand items) because these two facts are evaluated first in the ordered conditions.  

**Rejection:**  
Labels like "Free shipping" are incorrect in cases where **a and b** are true, as the promotion is determined by the priority of conditions.

## OD06-004



**Revised Skill:**  
The promotion is determined by evaluating three conditions in order:  
1. **If the customer is a Member (b) and placed the order through the app (c)**, the promotion is **"Double points"**.  
2. **If the merchandise subtotal is ≥ CNY 200 (d)**, the promotion is **"Free shipping"**.  
3. **If the order includes a store-brand item (e)**, the promotion is **"CNY 20 off"**.  
If none apply, the default is **"No promotion"**.  

**Target Label:**  
The correct promotion depends on the first true condition above.  

**Predicted Correctness:**  
- For **in_bucket** records:  
  - The first example (e true, d true) would trigger **"Free shipping"** (condition 2) instead of "CNY 20 off" (condition 3). The submitted "No promotion" was incorrect (matches expected: false).  
  - The second example (e true, d false) would trigger **"CNY 20 off"** (condition 3), so "No promotion" was incorrect (matches expected: false).  
- For **cross_feedback** records:  
  - Cases where **b and c** are true (e.g., "Double points" correct) override e.  
  - Cases where **d** is true (e.g., "Free shipping" correct) override e.  
  - Cases where **e** is true but no higher conditions apply result in "CNY 20 off."  

**Uncertainties:**  
- The exact ordering of conditions (e.g., whether d or e takes precedence) is inferred from counterexamples.  
- Some cross_feedback records lack sufficient data to confirm all condition interactions (e.g., unknown predictions).

## OD06-005



**Reusable Skill:**  
If the customer is a **Member** (b) and the order was placed on **Saturday or Sunday** (f), then apply **"Double points"**.  

**Testable Condition:**  
When **b (Membership status is "Member")** and **f (Order placed on Saturday/Sunday)** are both true, the label **"Double points"** is correct. This overrides other conditions and defaults.  

**Rationale:**  
- The example shows **b** and **f** are true, and the correct label is **"Double points"**.  
- Other conditions (e.g., subtotal ≥ CNY 200, app usage, store-brand items) are irrelevant here, as they are false in this case.  
- The rule avoids conflicts by using **b AND f** as a prioritized condition, ensuring "Double points" applies to members placing weekend orders, regardless of other factors.  

**Counterexample Rejection:**  
If **b** or **f** is false, this rule does not apply. For instance, a non-member placing a weekend order would not qualify for "Double points" under this rule.

## OD06-006



The skill is: **"Free shipping" is applied if the order includes a store-brand item (e) OR the merchandise subtotal is at least CNY 200 (d), regardless of other factors.**  

**Testable condition**:  
If **(e OR d)** is true, then **"Free shipping"** is the correct label.  

**Validation**:  
- All six examples meet **(e OR d)**:  
  - Orders 1, 2, 4, 6: **e** is true.  
  - Orders 2, 3, 4, 5: **d** is true.  
- No example where **(e OR d)** is false has **"Free shipping"** as the correct label (none exist in this data).  

**Counterexample check**:  
- A hypothetical order with **e = false** and **d = false** would not qualify for **"Free shipping"** under this rule.  

**Rejection**:  
If an observation has **e = false** and **d = false**, the label **"Free shipping"** is excluded.

## OD06-007



**Skill:**  
If the merchandise subtotal is less than CNY 200 **and** the order contains no store-brand items, then the default promotion "No promotion" applies.  

**Testable Condition:**  
When **d** (subtotal < CNY 200) is **false** (i.e., subtotal < 200) **and** **e** (store-brand item) is **false** (i.e., third-party brands only), the correct label is "No promotion".  

**Rejection:**  
This rule excludes labels other than "No promotion" in such cases.
