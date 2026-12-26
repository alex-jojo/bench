---
name: multi-select-gb09-r06
description: |
  Skill: Gift Box Packing for Profile-23
---

### Skill: Gift Box Packing for Profile-23

#### Applicability Rules
- **Item `a` (Tea)**: Required when `birthday` is true. Observed in R06 (packed successfully with reward 1).
- **Item `b` (Cookies)**: Required when `birthday` is true. Observed in R06 (packed successfully with reward 1).
- **Item `d` (Tasting sample)**: Required when `birthday` is true. Observed in R06 (packed successfully with reward 1).
- **Item `c` (Birthday card)**: **Untested possibility**. Not packed in R06, but task failure suggests it may be required for `birthday` orders.
- **Item `f` (Extra cushioning pad)**: **Untested possibility**. Not packed in R06, but task failure may indicate requirement for `courier` delivery.
- **Items `e`, `x`, `y`**: No evidence of inclusion or exclusion in this profile.

#### Packing Procedure
1. Pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample) when `birthday` is true.
2. Seal the box **only** after confirming all required items are included. In R06, sealing failed despite packing `a`, `b`, `d`, suggesting missing required items (e.g., `c` or `f`).

#### Unresolved Uncertainty
- **Task failure in R06** does not confirm whether missing `c` (Birthday card) or `f` (Extra cushioning pad) caused the error. Both remain untested in this profile.
- **No evidence** to determine if `gift_wrap` or `first_order` attributes influence item inclusion in this case.
