---
name: multi-select-gb01-r01
description: |
  Skill: Gift Box Packing Rules (Profile-18)
---

```markdown
### Skill: Gift Box Packing Rules (Profile-18)

#### Applicability
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `gift_wrap` is false.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **d (Tasting sample)**: Untested; no clear rule.  
- **e (Decorative ribbon)**: Untested; no clear rule.  
- **x (Brand sticker)**: Untested; no clear rule.  
- **y (Coaster)**: Untested; no clear rule.  

#### Packing and Sealing Procedure
1. **Pack** items based on the above conditions.  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

#### Unresolved Uncertainties
- **a (Tea)**: Could also depend on `first_order` (false in this case) or `birthday` (false).  
- **b (Cookies)**: Might require `member` true, but not confirmed in this example.  
- **d, e, x, y**: No evidence from this trajectory to determine their inclusion.  

#### Cited Evidence
- **R01**: Sealed box contains `a`, `b`, `f` when `member=true`, `courier=true`, `gift_wrap=false`.  
- **R01**: `c` is excluded (birthday=false), `d`, `e`, `x`, `y` are untested.  
```
