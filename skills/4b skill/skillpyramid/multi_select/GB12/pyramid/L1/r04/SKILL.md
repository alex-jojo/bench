---
name: multi-select-gb12-r04
description: |
  When to use multi-select-gb12-r04.
---

### Skill: Birthday Card and Ribbon for Birthday Occasions

**Applicability:**
- **c**: Required when `birthday` is true (confirmed in R04).
- **e**: Required when `birthday` is true and `gift_wrap` is false (untested possibility; evidence only shows inclusion in R04).
- **b, a**: Unresolved; no clear attribute links to their inclusion in R04.
- **d, f, x, y**: Never required (evidence rules them out).

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-based-item-selection-and-sealing | when: evaluating order attributes | provides: item selection and sealing procedure]
   - The attribute-based method determines required items based on `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` attributes.
   - Sealing occurs only when the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **b** (Cookies) and **a** (Tea) may be required under other unobserved conditions (e.g., `member` or `first_order`), but no evidence supports this in R04.
- **d** (Tasting sample) and **f** (Cushioning) are never required, as confirmed by the absence of their inclusion in successful outcomes.

**Citation:**
- R04: `c` is required for `birthday` true. `e` is included despite `gift_wrap` false, suggesting untested rules for `birthday` and `gift_wrap` interactions. Other items (b, a) are packed without clear attribute justification.
