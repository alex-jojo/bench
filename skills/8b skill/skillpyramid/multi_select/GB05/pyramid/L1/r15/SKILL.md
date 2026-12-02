---
name: multi-select-gb05-r15
description: |
  Gift Packing Skill for Profile: birthday=false, member=true, first_order=true, gift_wrap=false, courier=true
---

## Gift Packing Skill for Profile: birthday=false, member=true, first_order=true, gift_wrap=false, courier=true

### Applicability Rules
- **a (Tea):** Required via `member` attribute (confirmed by mapping logic).
- **b (Cookies):** Required via `first_order` attribute (confirmed by mapping logic).
- **d (Tasting sample):** Required via `courier` attribute (confirmed by mapping logic).
- **f (Extra cushioning pad):** Required via `courier` attribute (confirmed by mapping logic).
- **x (Brand sticker):** Explicitly excluded by reward=0 in this profile.
- **e (Decorative ribbon):** Not required due to `gift_wrap` = false.
- **y (Coaster):** Untested; no evidence in this profile's trajectory.

### Packing & Sealing Procedure
1. [reuse skill: attribute-to-item-mapping | when: `gift_wrap`, `first_order`, `birthday`, `member`, `courier` | provides: attribute-driven item inclusion]
2. Filter out **x** from the mapping output (explicit exclusion in this profile).
3. Pack all remaining items returned by the mapping logic, ensuring no extras or omissions.
4. Seal the box only after confirming the box contains exactly the items from the mapping output.

### Unresolved Uncertainty
- **y** may depend on unobserved attributes (e.g., `gift_wrap` or `courier`). No conflicting evidence exists in this profile's trajectory to rule out its inclusion or exclusion.
