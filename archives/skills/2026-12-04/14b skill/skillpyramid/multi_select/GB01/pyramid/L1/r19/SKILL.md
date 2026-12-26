---
name: multi-select-gb01-r19
description: |
  Provisional Skill for Gift Packing with Delegated Core Rules
---

### Provisional Skill for Gift Packing

#### Applicability Rules
- **Item `a` (Tea)**: Required when `birthday` is **true**.  
- **Item `b` (Cookies)**: Required when `birthday` is **true**.  
- **Item `c` (Birthday card)**: Delegated to `core-packing-rules` based on `birthday` attribute.  
- **Item `f` (Extra cushioning pad)**: Delegated to `core-packing-rules` based on `courier` attribute (excluded in this profile where `courier=false`).  

#### Packing and Sealing Procedure
1. Pack one unit each of `a` (Tea) and `b` (Cookies) when `birthday` is **true**.  
2. [reuse skill: core-packing-rules | when: birthday, gift_wrap, courier attributes | provides: pack c, e, f based on attributes]  
3. Seal the box **only** when the box contains exactly `["a", "b", "c"]` (no duplicates, no extras).  

#### Unresolved Uncertainty
- **Item `f`**: This trajectory rules out its inclusion for this specific profile (`courier=false`), but further evidence is needed to generalize (e.g., does `f` ever belong in other profiles?).  
- **Other items** (`d`, `e`, `x`, `y`): No evidence in this trajectory to determine inclusion conditions.  

#### Cited Evidence
- **Trajectory R19**: Task failed after packing `["f", "a", "b", "c"]` (extra `f` caused failure). Rewards confirm `a`, `b`, `c` were required, but `f` earned 0 points (unneeded).  

#### Notes
- A single example cannot establish universal rules. Alternative explanations (e.g., `f` required under other conditions) remain plausible.
