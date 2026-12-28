---
name: multi-select-gb10-r14
description: |
  Skill: Gift Box Packing Rules for Profile-14
---

```markdown
### Skill: Gift Box Packing Rules for Profile-14

**Applicability:**
- **a (Tea):** Required when `first_order` is true (provisional, untested in other profiles).
- **b (Cookies):** Required when `first_order` is true (provisional, untested in other profiles).
- **c (Birthday card):** Required when `birthday` is true (evident from R14, where `birthday` is false → excluded).
- **d (Tasting sample):** Required when `first_order` is true (provisional, untested in other profiles).
- **e (Decorative ribbon):** Required when `gift_wrap` is true (evident from R14, where `gift_wrap` is true → included).
- **f (Extra cushioning pad):** Required when `gift_wrap` is true (evident from R14, where `gift_wrap` is true → included).
- **x (Brand sticker):** Never required (not included in R14, no evidence of inclusion in other profiles).
- **y (Coaster):** Never required (not included in R14, no evidence of inclusion in other profiles).

**Packing and Sealing Procedure:**
1. **Pack** items based on the order attributes:
   - If `gift_wrap` is true, include **e** (ribbon) and **f** (cushioning).
   - If `birthday` is true, include **c** (birthday card).
   - If `first_order` is true, include **a** (tea), **b** (cookies), and **d** (tasting sample).
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **a (Tea):** Its inclusion may depend on `first_order` or `member` (provisional, no evidence from other profiles).
- **b (Cookies) and d (Tasting sample):** Their inclusion may depend on `first_order`, but no other trajectories confirm this rule.
- **x (Brand sticker) and y (Coaster):** No evidence supports their inclusion in any profile.

**Cited Evidence:**
- **R14 (profile-14):** `gift_wrap` = true → e and f included; `birthday` = false → c excluded; `first_order` = true → a, b, d included.
- **Unconfirmed Possibility:** `member` = true may influence inclusion of a, b, or d (no other trajectories to test).
```
