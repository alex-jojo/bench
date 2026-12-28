---
name: multi-select-gb02-r19
description: |
  Skill: Gift Box Packing Policy for Birthday and Gift Wrap Orders
---

```markdown
# Skill: Gift Box Packing Policy for Birthday and Gift Wrap Orders

## Applicability
- **c (Birthday card)**: Required when `birthday` is true.  
  - **Evidence**: In the recorded episode (R19), `birthday` was true, but the sealed box lacked `c`, leading to a failed task. This implies `c` is required for `birthday` = true.  
  - **Unresolved**: No other evidence confirms or denies `c` under other conditions.

- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
  - **Evidence**: In R19, `gift_wrap` was true, and `e` was packed (rewarded), suggesting it is required for `gift_wrap` = true.  
  - **Unresolved**: No evidence rules out `e` under other conditions.

- **a (Tea)**, **b (Cookies)**, **f (Extra cushioning pad)**: Not required by the current attributes.  
  - **Evidence**: These items were packed in R19 but not required (e.g., `f` was packed but got 0 reward, indicating it was unneeded).  
  - **Unresolved**: Their inclusion may depend on untested attributes (e.g., `member`, `first_order`, `courier`).

## Packing and Sealing Procedure
1. **Pack** `c` if `birthday` is true.  
2. **Pack** `e` if `gift_wrap` is true.  
3. **Pack** other items only if explicitly required by untested attributes (e.g., `member`, `first_order`, `courier`).  
4. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- The inclusion of `a`, `b`, and `f` is untested and may depend on factors not specified in the current evidence.  
- The policy does not clarify whether `member` or `first_order` influence item selection.  
- The failure in R19 (task_success: false) suggests that the correct box may require additional items (e.g., `c`) not included in the sealed box.  
```
