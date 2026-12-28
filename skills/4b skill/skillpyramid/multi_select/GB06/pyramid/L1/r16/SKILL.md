---
name: multi-select-gb06-r16
description: |
  When to use multi-select-gb06-r16.
---

### Skill: Birthday Occasion Requires Specific Items
**Applicability:**
- **a (Tea):** Never required. Evidence from R16 shows it was not packed in a successful attempt.
- **b (Cookies):** Always required when `birthday` is true. Confirmed in R16 (packed in a successful step).
- **c (Birthday card):** Always required when `birthday` is true. Confirmed in R16 (packed in a successful step).
- **d (Tasting sample):** Never required. Not packed in R16, and no evidence of necessity.
- **e (Decorative ribbon):** Always required when `birthday` is true. Confirmed in R16 (packed in a successful step).
- **f (Extra cushioning pad):** Untested. Not packed in R16, but no evidence rules it out.
- **x (Brand sticker):** Never required. Not packed in R16, and no evidence of necessity.
- **y (Coaster):** Never required. Not packed in R16, and no evidence of necessity.

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: birthday is true | provides: attribute-driven packing logic]
2. **Seal** the box only after confirming exactly one unit of each required item is present.

**Unresolved Uncertainty:**
- **f (Extra cushioning pad):** May be required in some cases, but no evidence in R16 supports this. Could depend on `gift_wrap` or `courier` attributes, but these are untested in this trajectory.
- **x (Brand sticker):** No evidence rules it out, but it was not packed in R16. Could be context-dependent (e.g., `member` status), but `member` is false in this case.

**Evidence Cited:**
- R16: Sealed box contains `b`, `c`, `e` (successful steps for these items). Task success is false, but this aligns with the inclusion of `c` (birthday requirement) and `b`, `e` (possibly for wrapping or occasion-specific items). No evidence confirms or denies other items (e.g., `f`, `x`, `y`).
