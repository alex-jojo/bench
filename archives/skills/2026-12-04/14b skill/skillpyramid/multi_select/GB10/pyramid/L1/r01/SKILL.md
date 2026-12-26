---
name: multi-select-gb10-r01
description: |
  Provisional Skill for Gift Box Packing with Reused Birthday/Courier Logic
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules (Based on R01, profile-25)
- **Item `c` (Birthday card)** is **always required** when `birthday` is true.  
  - Observed in R01 (birthday: true), and reward granted for its first pack.  
- **Item `f` (Extra cushioning pad)** is **required when `courier` is true**.  
  - Observed in R01 (courier: true), and reward granted for its first pack.  
- **Item `a` (Tea)** and **`b` (Cookies)** are **not confirmed required**.  
  - Packed in R01 but no evidence of necessity (task failed, and their inclusion may be coincidental or over-packed).  
- **Item `y` (Coaster)** is **not confirmed required**.  
  - Packed in R01 (reward: 0 for this step), suggesting it may be unneeded or over-packed.  

#### Packing and Sealing Procedure
1. [reuse skill: pack-birthday-card-and-cushioning | when: birthday/courier attributes are true | provides: conditional packing of `c` and `f`]
2. Avoid packing items not explicitly tied to the order attributes (e.g., `a`, `b`, `y` in this case).  
3. Seal the box only when **exactly one unit** of required items is present (no extras, no omissions).  

#### Unresolved Uncertainties
- **Gift wrap (`gift_wrap`: true) requirements**: No item directly tied to gift wrapping (e.g., `e` [Decorative ribbon]) was packed in R01. Whether `y` (Coaster) or `e` is required remains untested.  
- **Member status or first_order impact**: No items in R01 were influenced by `member` (false) or `first_order` (false).  
- **Alternative explanations**: The failed task might have omitted a required item (e.g., `e`) or included an unneeded one (e.g., `y`).  

#### Cited Trajectory
- **R01**: Task failed with box contents `["a", "c", "f", "b", "y"]`. Rewards for `a`, `c`, `f`, `b` suggest they were considered required, but the outcome invalidates this.  

> **Note**: A single example cannot confirm always/never rules. Further data is needed to resolve ambiguities about `e`, `y`, and other items.
