---
name: multi-select-gb06-r10
description: |
  Skill: Gift Box Packing Rules for Profile-01 with delegated ribbon rule
---

### Skill: Gift Box Packing Rules for Profile-01

**Applicability Rules:**
- **Item c (Birthday card):** Required **if** `birthday` is true.  
  - *Established by:* In trajectory R10, `birthday` is true, but the box omitted item `c`, leading to `task_success`: false. This suggests `c` is required for birthday orders.  
  - *Unresolved:* No other examples confirm or refute this rule.  
- **Item e (Decorative ribbon):** [reuse skill: gift-wrap-decorative-ribbon | when: evaluating e inclusion | provides: gift_wrap-based decision]  
  - *Delegated to:* gift-wrap-decorative-ribbon skill for consistent `gift_wrap`-driven inclusion logic  

**Packing & Sealing Procedure:**  
1. If `birthday` is true, pack item `c` (Birthday card)  
2. [reuse skill: gift-wrap-decorative-ribbon] to determine inclusion of item `e`  
3. Pack other items (`a`, `b`, `f`, `x`, `y`) based on unresolved rules  
4. Seal box only when it contains exactly required items  

**Unresolved Uncertainty:**  
- Whether `a`, `b`, `f`, `x`, or `y` are required under any conditions.  
- The exact role of `gift_wrap` in determining item inclusion for non-`e` items.  

**Citations:**  
- Trajectory R10: `birthday` = true, `gift_wrap` = false, box omitted `c` (task failure).  
- gift-wrap-decorative-ribbon: Canonicalized rule for `e` inclusion based on `gift_wrap`  

## Inputs / Expected Context
- `birthday` boolean attribute from the order slip
- `gift_wrap` boolean attribute from the order slip
- [reuse skill: gift-wrap-decorative-ribbon | when: evaluating e inclusion | provides: gift_wrap-based decision]

## Workflow
1. If `birthday` is true, pack item `c` (Birthday card)  
2. [reuse skill: gift-wrap-decorative-ribbon] to determine inclusion of item `e`  
3. Pack other items (`a`, `b`, `f`, `x`, `y`) based on unresolved rules  
4. Seal box only when it contains exactly required items  

## Verification
- Confirm item `e` is included if and only if `gift_wrap` is true (via delegated skill)  
- Ensure no extra units of `e` are packed  
- Validate other items follow their respective rules  

## Constraints / Guardrails
- Delegates `e` inclusion logic to gift-wrap-decorative-ribbon skill  
- Only applies to item `e` (Decorative ribbon) for gift_wrap-based decisions  
- Other items (`a`, `b`, `f`, `x`, `y`) follow unresolved rules  
- Depends on `birthday` and `gift_wrap` attributes for conditional packing
