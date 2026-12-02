---
name: multi-select-gb03-r11
description: |
  Skill: Gift Box Packing Rules for Profile-29
---

### Skill: Gift Box Packing Rules for Profile-29  
**Applicability Conditions**  
- **Item `c` (Birthday card)**: Required if `birthday` is true.  
- **Item `d` (Tasting sample)**: Required if `gift_wrap` is true.  
- **Item `f` (Extra cushioning pad)**: Required if `courier` is true.  
- **Items `a` (Tea) and `b` (Cookies)**: Required if `first_order` is true.  
- **Items `e` (Decorative ribbon), `x` (Brand sticker), `y` (Coaster)**: Not included in this profile, but no definitive rules are established due to lack of historical data.  

**Packing and Sealing Procedure**  
1. Pack `d` (Tasting sample) if `gift_wrap` is true.  
2. Pack `f` (Extra cushioning pad) if `courier` is true.  
3. Pack `a` (Tea) and `b` (Cookies) if `first_order` is true.  
4. Pack `c` (Birthday card) if `birthday` is true.  
5. Seal the box only after confirming all required items are included (no extra or missing units).  

**Unresolved Uncertainty**  
- **Items `e`, `x`, `y`**: No evidence rules out their inclusion in other profiles. Their conditions remain untested.  
- **Alternative explanations**:  
  - `a` and `b` might depend on `gift_wrap` instead of `first_order`, but this is untested.  
  - `d` could be tied to `member` or `courier` in other cases, but this is not confirmed.  

**Cited Evidence**  
- Trajectory `R11` (profile-29): `birthday=true`, `gift_wrap=true`, `courier=true`, `first_order=true` → Final box includes `d`, `f`, `a`, `b`, `c`.  
- No conflicting examples in this dataset.  

**Note**: This skill applies only to the observed profile. Generalization to other profiles requires additional data.
