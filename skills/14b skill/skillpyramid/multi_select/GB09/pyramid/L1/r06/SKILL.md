---
name: multi-select-gb09-r06
description: |
  Provisional Skill for Gift Box Packing with Courier Cushioning
---

### Provisional Skill for Gift Box Packing with Courier Cushioning

#### Inclusion Conditions (Based on R06, profile-23)
- **c (Birthday card)**: Required when `birthday` is true.  
  - *Observation*: In R06, `birthday` was true, but the final box lacked item `c`, contributing to task failure.  
  - *Evidence*: Absence of `c` in the sealed box (which contained `d`, `a`, `b`) likely caused the failure.  

- **a (Tea), b (Cookies), d (Tasting sample)**:  
  - *Unresolved*: Their inclusion in the box earned rewards (1 point each), suggesting they were considered required at the time. However, the final box was incorrect, implying at least one of these items was unneeded or missing a critical component (e.g., `c`).  
  - *Uncertainty*: No definitive rule can be derived from a single example.  

- **f (Extra cushioning pad)**: Required when `courier` is true (delivery via courier service).  
  - *Delegation*: Handled by [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery | provides: pack item f].

- **Other items (e, x, y)**: No evidence of inclusion or exclusion in this trajectory.  

#### Packing Procedure
1. Check if `birthday` is true. If yes, include `c` (Birthday card).  
2. Pack items `a`, `b`, and `d` (Tea, Cookies, Tasting sample) if they align with the order attributes.  
3. Check if `courier` is true. If yes, [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery | provides: pack item f].  
4. Seal the box only when all required items are present and no extras.  

#### Unresolved Uncertainty
- The role of `d` (Tasting sample) and the necessity of `a`/`b` (Tea/Cookies) remain ambiguous.  
- No evidence supports or rules out conditions for `e`, `x`, or `y` in this profile.  

#### Cited Trajectory
- **R06**: `birthday`: true, `first_order`: true, `courier`: true. Final box: `["d", "a", "b"]`, `task_success`: false.

#### Verification
- Confirm that item `c` is present in the box when `birthday`: true.  
- Confirm item `f` is present when `courier`: true and absent when `courier`: false.  
- Ensure items `a`, `b`, and `d` are included only if required by the order attributes.  
- Validate that the box contains exactly one unit of every required item and no extras.  

#### Constraints / Guardrails
- This skill assumes the `courier` flag is explicitly provided in the order attributes.  
- The inclusion of items `a`, `b`, and `d` remains subject to unresolved uncertainty and may require further validation.  
- The reuse of `pack-extra-cushioning-pad-for-courier` is limited to courier delivery scenarios (`courier`: true).  

#### Output
- A gift box containing item `c` (if `birthday`: true), items `a`, `b`, and `d` (as required), and item `f` (if `courier`: true), sealed only when all required items are present and no extras.
