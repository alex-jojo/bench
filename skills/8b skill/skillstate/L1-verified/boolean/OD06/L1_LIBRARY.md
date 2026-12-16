# L1 Skill Library

## OD06-001

**Revised Skill**\
**Target Label**: "Free shipping" (when applicable), "Double points" (when applicable), "CNY 20 off" (when applicable), or "No promotion" (default).\
**Condition**:\
1. If the order was placed on Saturday or Sunday (f) **and** the subtotal is at least CNY 200 (d), the promotion is "Free shipping".\
2. If the customer has zero prior completed orders (a), the promotion is "Double points".\
3. If the order includes a store-brand item (e), the promotion is "CNY 20 off".\
4. Default: "No promotion".\

**Predicted Correctness**:\
- The revised rule aligns with cross_feedback examples, where "Free shipping" (condition 1) overrides "Double points" (condition 2) and "CNY 20 off" (condition 3) when both apply.\
- In_bucket examples show the model correctly prioritizes conditions, but some cases (e.g., f/d true with a true) may still conflict with observed outcomes due to unobserved interactions.\

**Uncertainty**:\
- The interaction between conditions (e.g., f/d and a both true) remains unobserved, as no data includes overlapping scenarios.\
- The prioritization of "Free shipping" over "Double points" may depend on business rules not explicitly captured in the facts.\

**Key Adjustments**:\
- Reordered conditions to prioritize "Free shipping" (f/d) first, ensuring it applies even if other conditions (a, e) are true.\
- Maintained logical precedence to avoid misapplying promotions based on condition order.\

**Final Rule**:\
Conditions are evaluated in order of f/d → a → e. If all are false, default to "No promotion".

## OD06-002

The reusable skill is that the promotion applied is **"CNY 20 off"** if the order includes a store-brand item (**e**) and is placed on a Saturday (**f**). This rule explains why the submitted label "Double points" was incorrect in both observations, as the correct promotion for the second observation (e and f true) is "CNY 20 off," and the first observation (e false) would default to another promotion (e.g., "No promotion" or "Free shipping"). The rule is testable by checking if **e AND f** are true.

**Skill:**\
If the order includes a store-brand item (e) **AND** is placed on a Saturday (f), the promotion is "CNY 20 off." Otherwise, evaluate other conditions. This rule aligns with the second observation's correct outcome and invalidates the submitted "Double points" label.

## OD06-003

The skill is: If the customer is a first-time order (a) and a member (b), then the promotion is "Double points". This rule explains why "Free shipping" was incorrectly submitted in all three cases, as the correct promotion in these scenarios is "Double points" based on the combination of a and b. The conditions for other promotions (like "CNY 20 off" or "Free shipping") are not met in these instances.

## OD06-004

The revised skill evaluates promotions based on the following prioritized conditions, adjusted to align with cross-feedback examples:

1. **"Double points"** applies if the customer is a **Member (b)** and is a **first-time order (a)**.\
2. **"CNY 20 off"** applies if the customer is a **first-time order (a)** and placed the order via the **app (c)**.\
3. **"Free shipping"** applies if the order was placed on a **weekend (f)** **OR** includes a **store-brand item (e)** **AND** the merchandise subtotal is at least CNY 200 (**d**).\
4. **"No promotion"** is the default if none of the above conditions are met.\

**Target Label:**\
- **"Double points"** (if **b AND a**)\
- **"CNY 20 off"** (if **a AND c**)\
- **"Free shipping"** (if **f OR (e AND d)**)\
- **"No promotion"** (default)\

**Predicted Correctness:**\
- For **"Double points"**: True if **b AND a** is satisfied.\
- For **"CNY 20 off"**: True if **a AND c** is satisfied.\
- For **"Free shipping"**: True if **f OR (e AND d)** is satisfied.\
- For **"No promotion"**: True if all conditions fail.\

**Uncertainty:**\
The original skill’s Free shipping condition (e AND f) was incorrect. The revised condition (f OR (e AND d)) aligns with cross-feedback examples where Free shipping applied even without both e and f. However, cases where multiple conditions overlap (e.g., **a AND b AND c**) remain ambiguous, requiring further clarification to resolve conflicts.\

**Key Adjustments:**\
- Free shipping now depends on **weekend placement (f)** or **store-brand items (e) with a subtotal ≥ CNY 200 (d)**.\
- Prioritization of conditions remains unchanged, but the Free shipping logic is refined to match observed promotions.\

This revised rule addresses contradictions in cross-feedback examples while retaining the original prioritization structure.

## OD06-005

The skill is: If a customer is a first-time order (a) and a member (b), apply "Double points". This rule aligns with the example where a=1, b=member, and the correct label is "Double points", as the first condition (a and b) is satisfied. Other conditions (e and f) are irrelevant here since the first condition takes precedence. The rule excludes "CNY 20 off" and "Free shipping" in this case.

## OD06-006

**Revised Skill**:\
The target label is **"Free shipping"** when the order includes a store-brand item (**e**) **or** the subtotal is at least CNY 200 (**d**). If neither condition is met, the default is **"No promotion"**. Membership status (**b**) does not override these conditions.\

**Condition**:\
Apply **"Free shipping"** if **(e OR d)** is true. If neither **e** nor **d** is true, default to **"No promotion"**.\

**Predicted Correctness**:\
The rule aligns with 5 in-bucket examples where **"Free shipping"** was correct (examples 2, 3, 5, 6, and 4), and excludes counterexamples where **e** or **d** was false (example 1). Uncertainty remains for cases where **other promotions** (e.g., "Double points" or "CNY 20 off") apply, as the current rule does not account for them.\

**Key Adjustments**:\
- Removed the requirement for **b is false** (non-member) to trigger **"Free shipping"**, as evidence shows membership status does not disqualify it.\
- Prioritizes **e OR d** as the sole trigger for **"Free shipping"**.\
- Resolves contradictions by aligning with observed cases where **"Free shipping"** applied even for members.\

**Uncertainty**:\
Cases involving **other promotions** (e.g., "Double points" or "CNY 20 off") or interactions with **order day** (**f**) are not explicitly modeled. The rule assumes **e** and **d** are the sole determinants for **"Free shipping"**.

## OD06-007

**Revised Skill:**\
The promotion applied is determined by the following conditions:\
- If the order includes a store-brand item (e), or was placed on a weekend (f), or the merchandise subtotal is at least CNY 200 (d), then **"Free shipping"** is applied.\
- If none of these conditions are met, the default is **"No promotion"**.\

**Target Label:** "Free shipping"\
**Condition on Public Facts:** If `e` (store-brand item) is true, or `f` (placed on weekend) is true, or `d` (subtotal ≥ CNY 200) is true, then apply "Free shipping". Otherwise, apply "No promotion".\
**Predicted Correctness:** The revised rule aligns with the in_bucket examples (all "No promotion" when none of d, e, or f are true) and accounts for cross_feedback cases where promotions like "Free shipping" apply when any of d, e, or f are true. However, the exact mapping between conditions and specific promotions (e.g., "Double points" or "CNY 20 off") remains uncertain due to limited data.
