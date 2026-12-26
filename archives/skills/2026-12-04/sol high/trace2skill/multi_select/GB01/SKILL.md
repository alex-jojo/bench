---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Pack exactly one unit of each item whose rule is true:

- `a` Tea and `b` Cookies: always.
- `c` Birthday card: `birthday`.
- `d` Tasting sample: `member AND first_order`.
- `e` Decorative ribbon: `gift_wrap`.
- `f` Extra cushioning pad: `courier`.
- `x` Brand sticker and `y` Coaster: never.

### How the rules were checked

Treat each trajectory as a fresh box. `ok: true` on a pack confirms placement, not necessity. For a historical first accepted pack, reward `1` means required and `0` means unneeded. A duplicate, rejection, or seal earns `0` without labeling an item; an untried item has no pack label. Use `task_success`, not total reward, to judge the final quantities.

For each ID independently, test the 112 distinct Boolean rules using zero, one, or two attributes: constants, single attributes and their negations, and every truth table on each attribute pair. The successful seals and first-pack labels below leave exactly the rules above. They also predict a quantity mismatch for every failed seal. In particular:
- For `a` and `b`, the positive labels in R03 steps 1 and 4, R04 steps 2–3, R06 steps 3–4, and the exact seals in R07 step 5, R08 step 5, and R09 step 4 rule out an exclusion based on any one or two attributes.
- For `c`, R02 step 5 and R20 step 4 differ only in birthday and give opposite labels. For `d`, R01 step 4 versus R11 step 5 isolates first order, and R09 step 4 versus R16 step 5 isolates membership. Those two attributes exhaust `d`'s allowance; R08 step 5 excludes it when both are false.
- For `e`, R02 step 5 versus R05 step 1 isolates gift wrapping. For `f`, the successful seals at R07 step 5 and R09 step 4 differ only in delivery method, and only `f` changes. The other recorded labels rule out a second-attribute exception for `c`, `e`, or `f`.
- For `x` and `y`, R03 steps 5 and 3 respectively, together with the exact seals at R01 step 4, R02 step 5, R09 step 4, R12 step 6, and R17 step 6, rule out every one- or two-attribute inclusion condition.

### Exact successful boxes

Profiles are five bits in this order: `birthday`, `member`, `first_order`, `gift_wrap`, `courier` (`1` = true). Each listed ID has quantity one; every unlisted ID has quantity zero.

- `01001`: `a b f` — R01 seal step 4.
- `10101`: `a b c f` — R02 seal step 5.
- `00111`: `a b e f` — R07 seal step 5.
- `10001`: `a b c f` — R08 seal step 5.
- `00110`: `a b e` — R09 seal step 4.
- `11011`: `a b c e f` — R10 seal step 6.
- `11110`: `a b c d e` — R12 seal step 6.
- `01110`: `a b d e` — R16 seal step 5.
- `10011`: `a b c e f` — R17 seal step 6.
- `00101`: `a b f` — R20 seal step 4.

### Failed-box checks

Each signed ID gives the first-pack label at that position, starting at step 1: `+` required, `−` unneeded. Extras are directly confirmed by reward `0`; the complete quantity differences, including any missing units, follow from the recovered rules.

- R03 `01000`: `+a −f −y +b −x −e`; seal step 7. Extra: one each of `f y x e`.
- R04 `11010`: `+c +a +b`; seal step 4. Missing: one `e`.
- R05 `10111`: `+e +f +b −x +c +a`; seal step 7. Extra: one `x`.
- R06 `11101`: `+d +c +a +b`; seal step 5. Missing: one `f`.
- R11 `01101`: `+b +a −x +f +d`; seal step 6. Extra: one `x`.
- R13 `01111`: `+b +d −x +e +f +a`; seal step 7. Extra: one `x`.
- R14 `10010`: `+e +a +c`; seal step 4. Missing: one `b`.
- R15 `00001`: `+b +f −d +a`; seal step 5. Extra: one `d`.
- R18 `10110`: `+c +a +b`; seal step 4. Missing: one `e`.
- R19 `11000`: `−f +a +b +c`; seal step 5. Extra: one `f`.

R04, R06, R14, and R18 show why earning a reward on every pack does not establish completeness. A failed seal alone only rules out the submitted quantities. No failed record here shares all five attributes with a successful one, so none of these differences is a directly observed same-profile repair. When such a pair is available, compare quantities; if they differ by exactly one unit, name the ID, say whether it was missing or extra in the failure, and cite both seal steps.

## Procedure

1. Read all five order attributes and determine the target quantity for all eight shelf IDs before packing. Do not treat a confirmed subset as complete or use a pack to test an item: live rewards are hidden and items cannot be removed.
2. Check that the session is open and `calls_left` covers all missing units plus one seal call. The 12-call budget includes rejected calls. Use `pack({"item":"<shelf ID>"})` once per missing required ID, in any order. Check `ok`, `box`, `status`, and `calls_left` after each call. Inspect the actual count before retrying so you do not add a duplicate.
3. Call `seal({})` only while open and after checking the entire box against the checklist: exactly one of every required ID and zero of every other ID.
