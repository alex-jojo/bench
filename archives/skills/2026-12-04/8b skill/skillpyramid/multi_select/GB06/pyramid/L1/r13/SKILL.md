---
name: multi-select-gb06-r13
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Reused Decorative Ribbon Logic
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Reused Decorative Ribbon Logic

#### Applicability Rules
- **b (Cookies)**: Required **if** `first_order` is true.  
  *Evidence*: In R13, `first_order` was true, and `b` was included.  
- **d (Tasting sample)**: Required **if** `first_order` is true.  
  *Evidence*: In R13, `first_order` was true, and `d` was included.  
- **c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: Absent in R13 (`birthday` was false), but absence does not rule out a rule.  
- **a (Tea)**: Possibly required **if** `gift_wrap` is true.  
  *Unresolved*: Included in R13 (`gift_wrap` true), but no other examples confirm or refute this.  
- **x (Brand sticker)** and **y (Coaster)**: No clear rule established.  
  *Unresolved*: Not included in R13, but absence does not confirm exclusion.  

#### Packing & Sealing Procedure
1. [reuse skill: gift-wrap-decorative-ribbon | when: evaluating e inclusion | provides: gift_wrap check]  
2. **Pack** `b` (Cookies) if `first_order` is true.  
3. **Pack** `d` (Tasting sample) if `first_order` is true.  
4. **Seal** the box only after confirming all required items are included and no extras are present.  

#### Unresolved Uncertainty
- **a (Tea)**: May or may not be required for `gift_wrap` (needs further examples).  
- **x (Brand sticker)** and **y (Coaster)**: No evidence to determine inclusion conditions.  
- **c (Birthday card)**: Required only if `birthday` is true (confirmed by absence in R13).  
- **e (Decorative ribbon)**: Inclusion logic delegated to `gift-wrap-decorative-ribbon` skill.  

#### Cited Evidence
- **R13**: `gift_wrap` (true), `first_order` (true), `birthday` (false). Sealed box included `b`, `d`, `a`, and `e` (via delegated rule).  
- **Untested possibilities**: `a`'s inclusion, `x`/`y`'s rules.  
- **Rules ruled out**: No evidence supports `c` being required when `birthday` is false.
