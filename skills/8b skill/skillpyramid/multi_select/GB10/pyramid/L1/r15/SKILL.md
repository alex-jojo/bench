---
name: multi-select-gb10-r15
description: |
  Skill: Gift Box Packing for First-Order Members (No Gift Wrap) with Reused Gift Wrap Logic
---

### Skill: Gift Box Packing for First-Order Members (No Gift Wrap) with Reused Gift Wrap Logic

#### Applicability Rules
- **Item a (Tea)**: Required if `first_order` is true and `member` is true.  
- **Item b (Cookies)**: Required if `first_order` is true and `member` is true.  
- **Item d (Tasting sample)**: Required if `first_order` is true and `member` is true.  
- **Item c (Birthday card)**: Never required unless `birthday` is true.  
- **Item e (Decorative ribbon)**: Never required unless `gift_wrap` is true.  
- **Item f (Extra cushioning pad)**: Not required in this profile; inclusion here led to a failed task.  
- **Item x (Brand sticker)**: Untested; may or may not be required.  
- **Item y (Coaster)**: Untested; may or may not be required.  

#### Packing & Sealing Procedure
1. **Check** if `gift_wrap` is true.  
2. **If `gift_wrap` is true**:  
   - [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: a, b, f]  
3. **If `gift_wrap` is false**:  
   - Pack **a**, **b**, and **d** in any order.  
   - Avoid packing **f**, **c**, **e**, **x**, or **y** unless explicitly required by other attributes.  
4. Seal the box only after confirming the box contains exactly **a**, **b**, and **d** (or **a**, **b**, and **f** if `gift_wrap` is true).  

#### Unresolved Uncertainty
- **Item f**: Packed in this case but not rewarded, suggesting it is not required for `first_order` and `member` true with `gift_wrap` false. However, its inclusion in other profiles (e.g., `gift_wrap` true) could vary.  
- **Items x and y**: No evidence in this trajectory; their inclusion depends on untested conditions.  
- **Item e**: Not included here, but `gift_wrap` is false. If `gift_wrap` were true, it might be required.  

#### Evidence
- **Trajectory R15**: Task failed due to inclusion of **f** (unneeded) and absence of **c** (not required). Rewards for **a**, **b**, and **d** confirm their necessity for this profile.  

#### Notes
- This rule applies only to the observed profile (`first_order` true, `member` true, `gift_wrap` false). Other profiles may require different items.  
- A single example cannot establish an "always" or "never" rule for untested items.
