---
name: multi-select-gb10-r03
description: |
  Gift Box Packing Rules with Conditional Item Inclusion using shared logic
---

### Skill: Gift Box Packing Rules with Conditional Item Inclusion

#### Applicability Conditions
- **Item `c` (Birthday card)**: Required **if** `birthday` is true.  
  - **Evidence**: In `R03`, `birthday` was true, and `c` was included in the successful box.  

- **Item `f` (Extra cushioning pad)**: Required **if** `gift_wrap` is true.  
  - **Evidence**: In `R03`, `gift_wrap` was true, and `f` was included in the successful box.  

- **Item `a` (Tea)**: Required **if** `gift_wrap` is true.  
  - **Evidence**: In `R03`, `gift_wrap` was true, and `a` was included.  

- **Item `b` (Cookies)**: Required **if** `gift_wrap` is true.  
  - **Evidence**: In `R03`, `gift_wrap` was true, and `b` was included.  

#### Packing and Sealing Procedure
1. **Check order attributes**: Confirm `birthday`, `gift_wrap`, and other flags.  
2. **Delegate to conditional logic**:  
   ```text
   [reuse skill: conditional-item-inclusion | when: birthday or gift_wrap flags are true | provides: item inclusion based on attributes]
   ```  
3. **Seal**: Call `seal()` only when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Alternative explanations**:  
  - `a` and `b` might be required for all gift-wrapped orders, regardless of `birthday`.  
  - `f` could depend on `courier` (e.g., extra cushioning for delivery).  
- **Constraints**: No evidence rules out these possibilities, but they remain untested.  

#### Cited Evidence
- **Trajectory `R03`**: Successful box included `f`, `a`, `b`, and `c` when `birthday` and `gift_wrap` were true.  
- **No conflicting data**: No failed attempts in this record contradict the observed rules.
