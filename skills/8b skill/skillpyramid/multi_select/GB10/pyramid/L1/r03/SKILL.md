---
name: multi-select-gb10-r03
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Reuse
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Reuse

#### Applicability Rules
- **Item c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: In trajectory R03, `birthday` is true, and the box includes item `c`. No conflicting evidence exists.  
- **Item f (Extra cushioning pad)**: Required **if** `gift_wrap` is true.  
  *Evidence*: In trajectory R03, `gift_wrap` is true, and the box includes item `f`. No conflicting evidence exists.  
- **Items e (Decorative ribbon), x (Brand sticker), y (Coaster)**: Not included in this case. **No rule** is established for their inclusion.  
  *Unresolved*: May depend on attributes not observed here (e.g., `member`, `courier`), but this example does not confirm.  

#### Packing and Sealing Procedure
1. Pack **item c** if `birthday` is true.  
2. [reuse skill: pack-a-b-f-for-gift-wrap | when: `gift_wrap` is true | provides: packs a, b, and f for gift wrap]  
3. Seal the box **only** when it contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Items e, x, y**: Their inclusion conditions are not determined by this single example.  
- **Other scenarios**: Rules may vary for orders with different attribute combinations (e.g., `member` = true, `courier` = true).  

#### Cited Evidence
- **Trajectory R03**: `birthday` = true, `gift_wrap` = true, and the box includes `c`, `f`, `a`, `b`.  
- **No conflicting examples**: No other trajectories are provided to test or rule out alternative rules.  

This skill applies to the observed conditions in trajectory R03 and preserves alternative explanations for untested cases.
