---
name: multi-select-gb03-r04
description: |
  Skill: Gift Box Packing Rules for Birthday and Gift Wrap Orders with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules for Birthday and Gift Wrap Orders with Conditional Item Inclusion

#### Applicability Rules:
- **Item `c` (Birthday card)**: Required **if** `birthday` is true.  
  - **Evidence**: In `R04`, `birthday` was true, but `c` was omitted from the sealed box, contributing to task failure.  
  - **Unresolved**: No other trajectories confirm or refute this rule.  
- **Item `a` (Tea) and `b` (Cookies)**: **Never required** for the observed conditions.  
  - **Evidence**: `R04` packed them, but task failure suggests they were unneeded.  
  - **Unresolved**: Could be required under other attribute combinations (e.g., `first_order` true).  
- **Items `x` (Brand sticker) and `y` (Coaster)**: **Never required** in this profile.  
  - **Evidence**: Not included in `R04` or any other recorded attempts.  

#### Packing & Sealing Procedure:
1. Pack `c` (Birthday card) if `birthday` is true.  
2. [reuse skill: conditional-include-e-f | when: gift_wrap=true | provides: decorative ribbon]  
3. [reuse skill: conditional-include-e-f | when: courier=true | provides: extra cushioning pad]  
4. Avoid packing `a`, `b`, `x`, or `y` unless other attributes (e.g., `first_order`) require them.  
5. Seal only when the box contains exactly the required items (no extras).  

#### Unresolved Uncertainty:
- Whether `e` and `f` are **always** required for `gift_wrap` (e.g., `R04` omitted `e`, but task failure may indicate it was missing).  
- Whether `a` and `b` are **never** required (e.g., could they be required for `first_order` or `member`? No evidence in this profile).  
- Whether `x` or `y` are required for `courier` deliveries (not tested here).  

#### Cited Evidence:
- `R04`: Task failure due to missing `c` (birthday true) and possibly `e` (gift_wrap true).  
- `R04` steps: `a`, `b`, and `f` were packed, but task success was false.
