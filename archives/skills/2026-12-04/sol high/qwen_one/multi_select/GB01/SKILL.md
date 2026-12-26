# Gift-box packing skill

Read the five order flags, then apply each rule independently.

- `a` — Tea: **always include**. Every successful box contained it; R03 step 1 also rewarded it on an unwrapped pickup.
- `b` — Cookies: **always include**. Every successful box contained it; R03 step 4 confirms it on that same pickup.
- `c` — Birthday card: **include iff `birthday`**. R16 step 5 and R12 step 6 differ only in `birthday`; the card appears only in R12.
- `d` — Tasting sample: **include iff `member` and `first_order`**. Changing only membership adds it between R09 step 4 and R16 step 5. Changing only first-order status takes it from absent at R01 step 4 to rewarded at R11 step 5. It is unneeded when both flags are false (R15 step 3).
- `e` — Decorative ribbon: **include iff `gift_wrap`**. Changing only wrapping adds it between R08 step 5 and R17 step 6. R03 step 6 confirms it is unneeded on an unwrapped pickup.
- `f` — Extra cushioning pad: **include iff `courier`**. Changing only delivery from pickup to courier adds it between R09 step 4 and R07 step 5. R03 step 2 confirms it is unneeded on pickup.
- `x` — Brand sticker: **never include**. It is absent from every successful box and earns 0 on its first placements at R03 step 5 and R05 step 4.
- `y` — Coaster: **never include**. It is absent from every successful box and earns 0 on its first placement at R03 step 3.

**Evidence and limits.** The successful seals (R01/4, R02/5, R07/5, R08/5, R09/4, R10/6, R12/6, R16/5, R17/6, R20/4; ID/step) cover every pair of flag values except pickup with `first_order=false` and pickup with `gift_wrap=false`. R03 fills those gaps for `a`, `b`, `e`, `f`, `x`, and `y`; the successful seals already cover every pair involving `birthday`. No alternative remains under the two-attribute limit. No successful and failed attempts share a profile, so there is no direct same-profile quantity comparison. A failed seal can still contain only rewarded placements: R06 steps 1–4 were all rewarded, but the box lacked `f` at step 5.

**Pack and seal.** While the session is `open`, call `pack` with `{"item":"<id>"}` once per required item, in any order. Check the updated `box` after each call: `ok` confirms placement, not that the item belongs. Items cannot be removed, and live rewards are hidden, so do not probe by packing extras. Reserve one call and call `seal({})` only when the box contains exactly one of each required item and nothing else.