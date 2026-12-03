# Pack a gift box

Read the five order flags before packing. The table gives the exact target. A successful seal labels everything present and absent. A first valid pack with reward 1 or 0 labels that item even when its box ultimately fails.

| ID | Pack one when | Evidence |
|---|---|---|
| `a` Tea | Always | Reward 1 in R01 step 3, R03 step 1 and R12 step 4 across different orders. |
| `b` Cookies | Always | Reward 1 in R01 step 1, R03 step 4 and R12 step 5. |
| `c` Birthday card | `birthday` | R02 step 1 and R08 step 4 include it. R20 step 4 seals without it on the same flags as R02 except for birthday. |
| `d` Tasting sample | Both `member` and `first_order` | R11 step 5 and R12 step 2 earn 1. A returning member seals without it in R01 step 4, as does a first-time nonmember in R20 step 4. A returning nonmember earns 0 in R15 step 3. |
| `e` Decorative ribbon | `gift_wrap` | R17 step 5 earns 1. R08 step 5 seals without it on the otherwise identical unwrapped order. |
| `f` Extra cushioning pad | `courier` | R07 step 3 earns 1. The otherwise identical pickup order seals without it in R09 step 4. R19 step 1 earns 0 on pickup. |
| `x` Brand sticker | Never | R03 step 5, R05 step 4 and R13 step 3 earn 0. All successful seals exclude it. |
| `y` Coaster | Never | R03 step 3 earns 0. Successful seals exclude it on varied profiles, including R01 step 4, R10 step 6 and R12 step 6. |

While the session is open, issue `pack(item)` once per required ID missing from `box`, in any order. A successful call appends one copy and there is no removal. Compare the full box, including counts, with the target and call `seal()` with empty arguments. Reserve one of the 12 calls for sealing. Live rewards are hidden.

Across R01–R20 these rules are uniquely determined within the stated class of policies using at most two attributes per item. Each order profile occurs only once, so there is no same-profile failed/successful pair for a direct one-unit comparison.
