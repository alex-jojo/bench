---
name: multi-select-gb04-r10
description: |
  Gift Box Packing for Gift Wrap and First Order with Conditional Item Inclusion
---

### Skill: Gift Box Packing for Gift Wrap and First Order

**Applicability Rules:**
- **Item 'a' (Tea):** Required when `gift_wrap` is true **and** `first_order` is true.  
- **Item 'e' (Decorative ribbon):** Required when `gift_wrap` is true.  
- **Item 'x' (Brand sticker):** Required when `first_order` is true.  
- **Item 'b' (Cookies):** Untested possibility; may be optional or context-dependent.  
- **Item 'd' (Tasting sample):** Untested possibility; may be optional or context-dependent.  
- **Item 'c' (Birthday card):** Never required unless `birthday` is true.  
- **Item 'f' (Extra cushioning pad):** Never required unless `courier` is true.  
- **Item 'y' (Coaster):** Unresolved; no evidence for or against inclusion.  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: gift_wrap is true and first_order is true | provides: core conditional item inclusion logic]  
2. Pack `a` (Tea) if `conditional-item-inclusion-based-on-attributes` returns true for item 'a'.  
3. Pack `e` (Decorative ribbon) if `conditional-item-inclusion-based-on-attributes` returns true for item 'e'.  
4. Pack `x` (Brand sticker) if `conditional-item-inclusion-based-on-attributes` returns true for item 'x'.  
5. Avoid packing `b`, `d`, or `y` unless additional attributes (e.g., `member`, `courier`) apply.  
6. Seal the box only after confirming all required items are included and no extras are present.  

**Unresolved Cases:**  
- The inclusion of `b` (Cookies) and `d` (Tasting sample) in the failed attempt (R10) suggests they may be optional or context-specific, but no clear rule governs their use.  
- The absence of `c` (Birthday card) and `f` (Cushioning pad) in the correct box (despite `birthday` being false and `courier` being false) confirms they are not required in this profile.  
- `y` (Coaster) remains untested; its inclusion depends on unobserved conditions.  

**Evidence:**  
- **R10:** The failed box included `b`, `d`, `a`, and `e` but omitted `x`, leading to a task failure. This implies `x` is required for `first_order` = true, while `b` and `d` are unneeded.  
- No other trajectories are provided to validate or refute these rules.  

**Note:** This skill applies only to the observed profile (`gift_wrap` = true, `first_order` = true). Other profiles require further analysis.
