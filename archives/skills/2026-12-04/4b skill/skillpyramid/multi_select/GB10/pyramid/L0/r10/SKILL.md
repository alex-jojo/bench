---
name: multi-select-gb10-r10
description: |
  Skill: Gift Box Packing Based on Order Attributes
---

```markdown
### Skill: Gift Box Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **c (Birthday card):** Not required in this profile (birthday is false).
- **d (Tasting sample):** Not required in this profile (no evidence of relevance).
- **e (Decorative ribbon):** Not required in this profile (gift_wrap is true, but not included).
- **x (Brand sticker):** Not required in this profile (no evidence of relevance).
- **y (Coaster):** Not required in this profile (no evidence of relevance).

**Packing and Sealing Procedure:**
1. **Pack items** based on the order attributes:
   - If `first_order` is true, include **a** (Tea) and **b** (Cookies).
   - If `courier` is true, include **f** (Extra cushioning pad).
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The role of `gift_wrap` (true in this profile) is unclear. While the box includes items unrelated to wrapping (e.g., no ribbon or sticker), this may reflect a policy where `gift_wrap` does not directly dictate item inclusion in this context. Further evidence is needed to confirm if `gift_wrap` influences other scenarios.

**Citation:**
- Trajectory ID: `R10`, Step 3: `pack(f)` included under `courier` true.  
- Trajectory ID: `R10`, Step 2: `pack(b)` and `pack(a)` included under `first_order` true.  
- Trajectory ID: `R10`, Step 4: `seal()` confirmed box contents matched required items.  
```
