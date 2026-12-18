---
name: multi-select-gb02-r19
description: |
  Gift Box Packing for Birthday with Gift Wrap (reused from conditional-item-inclusion)
---

### Skill: Gift Box Packing for Birthday with Gift Wrap (reused from conditional-item-inclusion)

#### Applicability Rules
- **Item c (Birthday card)**: Required **if** `birthday` is true.  
  - **Evidence**: In the failed attempt (R19), the box lacked `c` despite `birthday` being true. The correct box must include `c` for birthdays.  
  - **Unresolved**: No other examples confirm if `c` is always required for birthdays or if exceptions exist.  

- **Item e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  - **Evidence**: In R19, `e` was packed and rewarded, aligning with `gift_wrap` being true. The absence of `e` would violate the policy.  
  - **Unresolved**: No evidence rules out `e` being required for other attributes (e.g., `courier`).  

#### Packing and Sealing Procedure
1. **Check attributes**: Confirm `birthday` and `gift_wrap` are true.  
2. **Reuse conditional logic**:  
   ```text
   [reuse skill: conditional-item-inclusion | when: birthday or gift_wrap is true | provides: conditional item inclusion]
   ```
3. **Seal**: Call `seal()` only when the box contains exactly the items specified by the reused skill's logic.  

#### Unresolved Uncertainty
- The inclusion of `a` and `b` in R19 was rewarded, but their necessity is unconfirmed. They might be required for other attributes (e.g., `courier` or `first_order`).  
- The exclusion of `f` in the correct box (implied by R19's failure) does not rule out its use in other scenarios.  
- No examples confirm if `x` or `y` are required under any conditions.  

#### Cited Evidence
- **R19**: The failed box included `e` (correct) but lacked `c` (critical for birthdays) and included `f` (unneeded). This confirms `c` is required for birthdays and `f` is not.
