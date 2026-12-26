---
name: multi-select-gb09-r04
description: |
  Skill: Gift Box Packing Rules for Profile-01 with Courier Cushioning
---

### Skill: Gift Box Packing Rules for Profile-01

#### Applicability Rules:
- **c (Birthday card)**: Required **if** `birthday` is true.  
  - *Evidence*: In R04, `birthday` was true, and the box included `c`.  
- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  - *Evidence*: In R04, `gift_wrap` was false, yet `e` was included. This discrepancy suggests the rule may not apply here, or the inclusion was an error.  
- **f (Extra cushioning pad)**: Required **if** `courier` is true.  
  - *Evidence*: Explicitly tied to `courier` attribute via [reuse skill: pack-f-if-courier | when: courier is true | provides: cushioning pad for courier delivery]

#### Packing and Sealing Procedure:
1. **Pack** items based on the following rules:  
   - Always include `c` when `birthday` is true.  
   - Include `e` only if `gift_wrap` is true.  
   - Include `f` **only when** `courier` is true (via [reuse skill: pack-f-if-courier]).  
   - For other items (a, b, d, x, y), follow the policy of adding them if they appear in successful boxes, but verify against attributes.  
2. **Seal** the box only when it contains exactly the required items (no extras, no omissions).  

#### Unresolved Cases:
- **Item `e`**: The inclusion of `e` in R04 (with `gift_wrap` false) contradicts the hypothesis that it is required for `gift_wrap`. This could indicate an error in the packing process or an untested rule (e.g., `e` is always included).  
- **Items `a`, `b`, `d`, `x`, `y`**: No explicit attribute linkage was observed in this trajectory. These may depend on other attributes (e.g., `member`, `courier`, or `first_order`) or context not captured here.  

#### Cited Evidence:
- **R04**: Task failed due to an incorrect box (`e` included when `gift_wrap` was false).  
- **Observation**: The final box contained `c` (aligned with `birthday` true) but `e` (misaligned with `gift_wrap` false).  

This skill applies to orders with `birthday` true and `gift_wrap` false, but further data is needed to resolve ambiguities for other items.
