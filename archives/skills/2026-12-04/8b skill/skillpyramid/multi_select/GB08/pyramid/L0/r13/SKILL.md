---
name: multi-select-gb08-r13
description: |
  Skill: Gift Box Packing Conditions
---

### Skill: Gift Box Packing Conditions

#### Applicability Rules
- **Item 'c' (Birthday card)**: Required **if** `birthday` is true.  
  - **Evidence**: In trajectory R13, `birthday` is true, but the final box omitted 'c', leading to `task_success` false. The correct box should include 'c' for birthday.  
  - **Unresolved**: No other examples confirm this rule, but it aligns with the failure in R13.  

- **Item 'f' (Extra cushioning pad)**: Required **if** `gift_wrap` is true.  
  - **Evidence**: In R13, `gift_wrap` is true, and 'f' was packed (rewarded 1). The final box included 'f', but the task failed due to missing 'c'.  
  - **Unresolved**: Could also depend on `courier` or `first_order`, but no other data supports this.  

- **Item 'b' (Cookies)**: Required **if** `gift_wrap` is true.  
  - **Evidence**: In R13, `gift_wrap` is true, and 'b' was packed (rewarded 1). The final box included 'b', but the task failed due to missing 'c'.  
  - **Unresolved**: Could also depend on `member` or `first_order`, but no other data supports this.  

- **Item 'a' (Tea)**: Required **if** `gift_wrap` is true.  
  - **Evidence**: In R13, `gift_wrap` is true, and 'a' was packed (rewarded 1). The final box included 'a', but the task failed due to missing 'c'.  
  - **Unresolved**: Could also depend on `courier` or `first_order`, but no other data supports this.  

- **Item 'x' (Brand sticker)**: Not required in this profile.  
  - **Evidence**: In R13, `x` was packed but not rewarded (0), and the final box included it despite the task failure.  
  - **Unresolved**: Could be required for `courier` or `first_order`, but no other data confirms this.  

#### Packing & Sealing Procedure
1. **Check attributes**: Verify `birthday`, `gift_wrap`, and other flags.  
2. **Pack required items**:  
   - If `gift_wrap` is true, pack 'f', 'b', and 'a'.  
   - If `birthday` is true, pack 'c'.  
3. **Avoid unneeded items**: Do not pack 'x', 'd', 'e', or 'y' unless explicitly required.  
4. **Seal**: Only after the box contains exactly the required items (no extras).  

#### Unresolved Uncertainty
- **Item 'x'**: Could be required for `courier` or `first_order`, but no evidence confirms this.  
- **Item 'c'**: Confirmed for `birthday`, but no other examples verify this rule.  
- **Items 'd', 'e', 'y'**: No data indicates their inclusion conditions.  

#### Cited Observations
- **Trajectory R13**:  
  - `birthday` = true, `gift_wrap` = true, `courier` = true.  
  - Final box omitted 'c', leading to `task_success` false.  
  - 'x' was packed but not rewarded, suggesting it is not required.
