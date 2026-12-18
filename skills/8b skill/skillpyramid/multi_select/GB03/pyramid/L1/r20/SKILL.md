---
name: multi-select-gb03-r20
description: |
  Skill: Gift Box Packing for First-Time Members (No Gift Wrap) with Conditional Item Inclusion
---

### Skill: Gift Box Packing for First-Time Members (No Gift Wrap) with Conditional Item Inclusion

**Applicability Rules**  
- **Item 'a' (Tea):** Required when `first_order` is true and `member` is true.  
- **Item 'b' (Cookies):** Required when `first_order` is true and `member` is true.  
- **Item 'd' (Tasting sample):** Required when `first_order` is true and `member` is true.  
- **Items 'c' (Birthday card), 'x' (Brand sticker), 'y' (Coaster):** Not required in this profile.  

**Procedure**  
1. Pack `a`, `b`, and `d` in any order.  
2. [reuse skill: conditional-include-e-f | when: gift_wrap=true or courier=true | provides: e and f based on conditions]  
3. Seal the box after confirming all required items are included.  

**Unresolved Uncertainty**  
- The inclusion of `d` (Tasting sample) in this case may depend on untested factors (e.g., `first_order` alone, or a combination with `member`).  
- The absence of `c` (Birthday card) in this profile does not rule out its inclusion in other profiles where `birthday` is true.  

**Evidence**  
- **Trajectory R20:** A successful box with `a`, `b`, and `d` was sealed for `first_order=true`, `member=true`, and `gift_wrap=false`. No other items were included.  
- **Constraints:** No failed attempts in this trajectory provide direct contradictions.  

**Note:** This skill applies only to the observed profile. Alternative rules may exist for other combinations of attributes.
