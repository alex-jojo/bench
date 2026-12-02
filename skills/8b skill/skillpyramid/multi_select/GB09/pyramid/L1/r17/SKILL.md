---
name: multi-select-gb09-r17
description: |
  Gift Box Packing Rules with Reused Courier Cushioning Rule
---

### Gift Box Packing Rules

#### Applicability Rules
- **Item a (Tea)**: Required if `gift_wrap` is true.  
  *Evidence*: In R17 (`gift_wrap`: true), "a" was packed and rewarded. No conflicting evidence in this trajectory.  
- **Item b (Cookies)**: Required if `gift_wrap` is true.  
  *Evidence*: In R17 (`gift_wrap`: true), "b" was packed and rewarded. No conflicting evidence in this trajectory.  
[reuse skill: pack-f-if-courier | when: courier is true | provides: pack item f (Extra cushioning pad)]  

#### Unresolved Uncertainty
- **Items c (Birthday card), d (Tasting sample), e (Decorative ribbon), x (Brand sticker), y (Coaster)**:  
  - *Possibility 1*: These may be conditionally required based on unobserved attributes (e.g., `birthday` or `member`). For example, "c" (Birthday card) is excluded here (`birthday`: false), but no data confirms if it's always excluded.  
  - *Possibility 2*: These items may be optional or depend on additional rules not captured in this single example.  

#### Packing and Sealing Procedure
1. Pack "a" and "b" when `gift_wrap` is true.  
2. If `courier` is true, invoke the `pack-f-if-courier` skill to add item "f".  
3. Seal the box only after confirming the exact required items (no extra units).  

#### Cited Evidence
- **R17**: `gift_wrap` = true, `courier` = true; box contains ["a", "b", "f"], task_success = true.  
- No contradictory examples in this trajectory.  

#### Note
This skill is provisional and applies only to the observed conditions in R17. Other scenarios (e.g., `birthday` = true) require further analysis.
