---
name: multi-select-gb06-r15
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Reused Decorative Ribbon Rule
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability and Inclusion Conditions
- **Item a (Tea):** Required when `member` is true. Confirmed by reward in R15 (step 1).  
- **Item b (Cookies):** Required when `member` is true. Confirmed by reward in R15 (step 5).  
- **Item c (Birthday card):** **Not required** when `birthday` is false (as in R15). Its inclusion in the final box (step 7) led to task failure, indicating it is **unneeded** here.  
- **Item e (Decorative ribbon):** [reuse skill: gift-wrap-decorative-ribbon | when: `gift_wrap` is present | provides: e inclusion logic]  
- **Item f (Extra cushioning pad):** **Not required** when `courier` is false (as in R15). Its inclusion (step 3) was unrewarded, suggesting it is **unneeded**.  
- **Item x (Brand sticker):** Required when `member` is true. Confirmed by reward in R15 (step 4).  
- **Item y (Coaster):** **Not required** in this profile (no attributes trigger it).  

#### Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `x` if `member` is true.  
2. Avoid packing `c`, `e`, `f`, or `y` when `birthday`, `gift_wrap`, or `courier` are false.  
3. **Seal** only after confirming the box contains exactly the required items (no extras).  

#### Unresolved Uncertainty
- **Item c (Birthday card):** Could be required under other conditions (e.g., `first_order` true), but not in this profile.  
- **Item e (Decorative ribbon):** Might be required for `gift_wrap` in other scenarios, but not here.  
- **Item f (Extra cushioning pad):** Could be required for `courier` in other profiles, but not here.  

#### Evidence Summary
- **R15 (profile-02):** Task failure due to inclusion of `c`, `e`, and `f` when their attributes (`birthday`, `gift_wrap`, `courier`) were false. Rewards confirm `a`, `b`, and `x` are required for `member` = true.  
- **Untested Possibilities:** `c` might be required for `first_order` or `birthday` in other profiles.  
- **Rules Ruled Out:** `c`, `e`, and `f` are not required in this profile.
