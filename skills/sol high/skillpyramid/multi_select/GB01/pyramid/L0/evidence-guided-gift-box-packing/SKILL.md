---
name: evidence-guided-gift-box-packing
description: |
  Determine the exact gift-box contents from the store’s order attributes and historical evidence, then pack each required item once and seal.
---

# Evidence-Guided Gift Box Packing

## Purpose

Apply one fixed packing policy to the current order. Use successful boxes as exact quantity records and failed attempts as partial evidence, not as recipes.

## When to Use

Use for this store’s eight-item shelf and five-attribute order slip. Match all five attributes before using a historical box as an exact recipe. For profiles without a successful match, apply the policy established by the pooled records.

## Inputs / Expected Context

Read the order attributes in this order: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`. `birthday` and `gift_wrap` are true when the corresponding slip field is Yes. `member` means the customer is a store member; `first_order` means this is their first purchase from this store. `courier` means courier delivery; counter pickup is false.

Shelf IDs: `a` Tea, `b` Cookies, `c` Birthday card, `d` Tasting sample, `e` Decorative ribbon, `f` Extra cushioning pad, `x` Brand sticker, `y` Coaster.

The box starts empty. The live observation reports `ok`, any rejection `error`, the full `box` including duplicate units, `calls_left`, and `status`. Only `open` permits another action.

## Workflow

1. **Determine the required IDs before packing.** The pooled R01–R20 evidence uniquely supports these decisions under the fixed policy of at most two attributes per item:
   - `a` and `b`: Always include.
   - `c`: Include exactly when `birthday` is true.
   - `d`: Include exactly when both `member` and `first_order` are true.
   - `e`: Include exactly when `gift_wrap` is true.
   - `f`: Include exactly when `courier` is true.
   - `x` and `y`: Never include.

2. **Check the evidence when validating the policy.** A successful sealed box labels every shelf ID: one unit of each required item and zero of every other item. In a historical attempt, the first successful pack of an item earns 1 if required and 0 if unneeded. Zero on a duplicate, rejected call, or seal does not label the item. An unpacked item in a failed episode has no step label. For attempts with identical attributes, compare final quantities by ID against a successful box when available; a deficit is a missing unit and a surplus is an extra.

   To reconstruct the policy, test constants and every Boolean truth table on one or two order attributes separately for each ID. Reject rules that contradict any labeled profile. Keep missing-item constraints from failed boxes as disjunctions: at least one candidate was missing, not necessarily every candidate. The pooled item labels leave one rule per ID, and those rules satisfy all the missing-item constraints. Single-profile hypotheses are not store rules: for example, R01 alone permits member-only Tea, but R02 rules it out; R02 also rules out first order alone as sufficient for a tasting sample.

3. **Pack and seal.** Check that the box is open and there are enough calls for all missing required units plus one seal. Call `pack(item)` once per required shelf ID, in any order. After each call, verify `ok`, the updated quantities, `status`, and `calls_left`. If a call is rejected, read the error and reconcile the box and remaining budget before acting again. Once the open box contains exactly one of each required ID and nothing else, call `seal({})`.

## Verification

**Exact successful profiles.** Bits below follow the attribute order above (`1` = true). Each listed ID occurred once; all unlisted IDs occurred zero times.

- R01 `01001`: `a b f`
- R02 `10101`: `a b c f`
- R07 `00111`: `a b e f`
- R08 `10001`: `a b c f`
- R09 `00110`: `a b e`
- R10 `11011`: `a b c e f`
- R12 `11110`: `a b c d e`
- R16 `01110`: `a b d e`
- R17 `10011`: `a b c e f`
- R20 `00101`: `a b f`

**Failed profiles.** Each entry records what that attempt establishes on its own. Required and extra IDs below were packed once; unlisted IDs were not tested by a pack action.

- R03 `01000`: Required `a b`; extras `e f x y`; `c d` untested.
- R04 `11010`: Required `a b c`; no extras or duplicates. At least one of `d e f x y` was missing; the record does not identify which.
- R05 `10111`: Required `a b c e f`; extra `x`; `d y` untested. The extra sticker establishes an error, not that removing it alone would fix the box.
- R06 `11101`: Required `a b c d`; no extras or duplicates. At least one of `e f x y` was missing.
- R11 `01101`: Required `a b d f`; extra `x`; `c e y` untested.
- R13 `01111`: Required `a b d e f`; extra `x`; `c y` untested.
- R14 `10010`: Required `a c e`; no extras or duplicates. At least one of `b d f x y` was missing.
- R15 `00001`: Required `a b f`; extra `d`; `c e x y` untested.
- R18 `10110`: Required `a b c`; no extras or duplicates. At least one of `d e f x y` was missing.
- R19 `11000`: Required `a b c`; extra `f`; `d e x y` untested.

Before submission, compare the live box’s quantities with the computed target, not just the set of IDs. After submission, verify `ok: true` and `status: sealed`; those confirm submission, not the hidden final grade.

## Constraints / Guardrails

Every pack adds a unit, and no unit can be removed. `ok: true` confirms placement, not necessity. Live rewards are hidden, so never pack an uncertain item as a probe. The episode allows 12 calls, including rejected calls and sealing; reserve one for `seal({})`. A failed seal alone does not identify the mistake, and rewarded packs do not prove that the final box is correct. If new evidence conflicts with the policy, recheck the attributes, quantities, and reward labels before making irreversible calls.

## Output

A sealed box containing exactly one unit of every required shelf ID and no other units.
