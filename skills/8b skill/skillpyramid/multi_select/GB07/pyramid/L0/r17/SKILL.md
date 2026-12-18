---
name: multi-select-gb07-r17
description: |
  Skill: Gift Packing Rules Based on Order Attributes
---

### Skill: Gift Packing Rules Based on Order Attributes

#### Applicability Rules
- **Item a (Tea)**: Required when `first_order` is true. (Untested; no conflicting evidence in this trajectory.)
- **Item b (Cookies)**: Required when `first_order` is true. (Untested; no conflicting evidence in this trajectory.)
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true. (Confirmed by R17: `gift_wrap` is true, and the ribbon is included in the sealed box.)
- **Item c (Birthday card)**: Not included in this case despite `birthday` being true. This does not rule out its inclusion in other scenarios (e.g., if `member` is true). (Unresolved: Could depend on `member` or other untested conditions.)
- **Items d, f, x, y**: No evidence of inclusion or exclusion in this trajectory. (Unresolved: May depend on untested conditions or omitted in this example.)

#### Packing and Sealing Procedure
1. **Pack items** based on the following conditions:
   - Always include `e` (Decorative ribbon) if `gift_wrap` is true.
   - Consider including `a` and `b` if `first_order` is true (untested but observed in R17).
2. **Seal** the box only after confirming the box contains exactly the required items (no extra or missing units).  
   - Final check: Ensure the box matches the expected items for the given order attributes.

#### Unresolved Uncertainty
- The absence of `c` (Birthday card) in R17 does not confirm it is never required. It may depend on additional attributes (e.g., `member` being true) or untested rules.  
- The inclusion of `a` and `b` in R17 may or may not be tied to `first_order`; further examples are needed to validate this.  
- Items `d`, `f`, `x`, and `y` lack observed inclusion/exclusion patterns in this trajectory.  

#### Cited Evidence
- **R17**: `gift_wrap` is true, and `e` is included in the sealed box.  
- **R17**: `first_order` is true, and `a` and `b` are included, but no explicit rule links them to this attribute.  
- **R17**: `birthday` is true, but `c` is excluded, leaving its inclusion conditions unresolved.
