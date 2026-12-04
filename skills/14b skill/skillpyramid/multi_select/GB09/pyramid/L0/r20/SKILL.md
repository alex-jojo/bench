---
name: multi-select-gb09-r20
description: |
  Gift Box Packing Skill (Instance-specific)
---

### Gift Box Packing Skill (Instance-specific)

#### Applicability Rules
- **a (Tea)**: Required when `first_order` is true and `gift_wrap` is true.  
- **b (Cookies)**: Required when `first_order` is true and `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **y (Coaster)**: **Not required** when `gift_wrap` is true (evidence from R20: inclusion of `y` led to task failure).  

#### Procedure
1. **Pack required items**:  
   - Use `pack("a")` and `pack("b")` for first-time orders with gift wrapping.  
   - Use `pack("f")` if delivery is via courier.  
2. **Avoid unneeded items**:  
   - Do **not** pack `y` (Coaster) when `gift_wrap` is true (observed in R20: `y` was packed but caused failure).  
3. **Seal the box**:  
   - Confirm the box contains exactly one unit of each required item (`a`, `b`, `f`) and no extras.  

#### Unresolved Uncertainty
- **e (Decorative ribbon)**: Not evaluated in this trajectory. Its inclusion condition (e.g., under `gift_wrap`) remains untested.  
- **Other items** (`c`, `d`, `x`): No evidence in this record to determine their inclusion rules.  

#### Cited Evidence
- **R20**: Task failed due to inclusion of `y` (Coaster) in a profile with `gift_wrap=true` and `courier=true`. Rewards for `a`, `b`, and `f` confirm their requirement.  

#### Notes
- A single trajectory cannot establish universal rules (e.g., `e` may be required under other conditions).  
- Avoid overgeneralizing from this case.
