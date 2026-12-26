<trajectory_skill id="R01">
## Provisional skill: Pack and seal a gift box

**Verified profile (R01):** `birthday=false`, `member=true`, `first_order=false`, `gift_wrap=false`, `courier=true`. R01 step 4 sealed exactly one each of `a`, `b`, and `f`, and `task_success=true`.

### Item applicability

| Item | Decision for the verified profile | Example rules still consistent with R01 |
|---|---|---|
| `a` Tea | Include; rewarded at step 3 | Always, or when `member` |
| `b` Cookies | Include; rewarded at step 1 | Always, or when `member` |
| `c` Birthday card | Omit; absent at step 4 | Never, or when `birthday` |
| `d` Tasting sample | Omit; absent at step 4 | Never, or when `first_order` |
| `e` Decorative ribbon | Omit; absent at step 4 | Never, or when `gift_wrap` |
| `f` Extra cushioning pad | Include; rewarded at step 2 | When `courier`, or when `courier` and not `gift_wrap` |
| `x` Brand sticker | Omit; absent at step 4 | Never, or when `gift_wrap` |
| `y` Coaster | Omit; absent at step 4 | Never, or when not `courier` |

**Limits:** The example rules are hypotheses, not a complete list. R01 rules out *never* for `a`, `b`, and `f`, and *always* for `c`, `d`, `e`, `x`, and `y`. It does not establish any remaining rule or decide any other profile. The omitted items have no pack-step labels; their exclusion follows from the successful sealed box. No failed attempt was supplied for comparison.

**Procedure:** Read all five order attributes and evaluate each item separately. For the verified profile, call `pack(item)` once each for `a`, `b`, and `f`, in any order. For other profiles, use additional evidence rather than treating the hypotheses as rules. Check the returned `box` after each call: `ok: true` confirms placement, not requirement, and items cannot be removed. Reserve one call for `seal({})`; seal only when the box has exactly one of each required item and nothing else.
</trajectory_skill>

<trajectory_skill id="R02">
# Gift packing — provisional skill

**Verified profile (R02):** `birthday=true`, `member=false`, `first_order=true`, `gift_wrap=false`, `courier=true`. The successful seal at R02 step 5 establishes that the box requires exactly one each of `a`, `b`, `c`, and `f`, and no other items.

## Item applicability

Include or omit as shown **for the verified profile only**. The example rules are alternatives, not established policy.

- `a` (Tea) — Include. R02 step 4 earned 1. Always required and required only for first orders both fit.
- `b` (Cookies) — Include. R02 step 2 earned 1. Always required and required only for courier delivery both fit.
- `c` (Birthday card) — Include. R02 step 1 earned 1. A birthday-only rule and a birthday-and-nonmember rule both fit.
- `d` (Tasting sample) — Omit (R02 step 5). First order alone is ruled out as a sufficient condition; never required and required only for first orders by members both fit.
- `e` (Decorative ribbon) — Omit (R02 step 5). Never required and required only when `gift_wrap=true` both fit.
- `f` (Extra cushioning pad) — Include. R02 step 3 earned 1. A courier-only rule and a courier-and-first-order rule both fit.
- `x` (Brand sticker) — Omit (R02 step 5). Never required and member-only both fit.
- `y` (Coaster) — Omit (R02 step 5). Never required and pickup-only both fit.

R02 rules out **never required** for the four included items and **always required** for the four omitted items, but establishes neither constant rule for any item. The omitted items had no pack-step labels; their exclusion follows from the successful final box. No failed attempt or second profile was supplied for comparison.

## Pack and seal

Read all five order attributes and determine the required set before packing. Use the verified set for an exact profile match; for other profiles, seek more evidence rather than treating the example rules as confirmed. While the session is open, use `pack(item)` once per required ID, in any order. Check the updated `box` and `calls_left` after each call: `ok` confirms placement, not necessity, and items cannot be removed. Reserve one call for `seal({})`; use it only when the box contains exactly one of each required item and nothing else.
</trajectory_skill>

<trajectory_skill id="R03">
# Gift-packing skill (provisional)

**Recorded profile:** R03 was a returning member’s pickup order: `birthday=false`, `member=true`, `first_order=false`, `gift_wrap=false`, `courier=false`. The decisions below apply only to that profile.

- `a` — Tea: **Include one.** First pack earned 1 (R03 step 1).
- `b` — Cookies: **Include one.** First pack earned 1 (R03 step 4).
- `c` — Birthday card: **Unresolved.** Never packed, so there is no step label (R03 steps 1–7).
- `d` — Tasting sample: **Unresolved.** Never packed, so there is no step label (R03 steps 1–7).
- `e` — Decorative ribbon: **Omit.** First successful pack earned 0 (R03 step 6).
- `f` — Extra cushioning pad: **Omit.** First successful pack earned 0 (R03 step 2).
- `x` — Brand sticker: **Omit.** First successful pack earned 0 (R03 step 5).
- `y` — Coaster: **Omit.** First successful pack earned 0 (R03 step 3).

**Limits:** R03 step 7 sealed a failed box with four known extras: `e`, `f`, `x`, and `y`. Those extras explain the failure whether or not `c` or `d` was also missing. Without a successful box on the same profile, there is no one-unit comparison, and `{a, b}` alone is not confirmed. The record rules out *never required* for `a` and `b`, and *always required* for `e`, `f`, `x`, and `y`. It does not distinguish the remaining constant or at-most-two-attribute rules that fit these labels.

**Procedure:** Read the current order and resolve each item independently from the available evidence before packing. While `status` is `open`, call `pack(item)` once per required ID in any order. Check `box` and `calls_left` after each call: `ok: true` confirms placement, not necessity, and live rewards are hidden. Items cannot be removed, so do not use packing as a probe. Reserve one of the 12 calls for `seal()` with `{}`, and seal only when the box has exactly one of every required item and no extras.
</trajectory_skill>

<trajectory_skill id="R04">
# Provisional skill: Pack and seal a gift box

**Recorded profile:** `birthday=true`, `member=true`, `first_order=false`, `gift_wrap=true`, `courier=false` (R04, initial observation).

## Item applicability

- `a` — Tea: Required on this profile (R04, step 2, reward 1).
- `b` — Cookies: Required on this profile (R04, step 3, reward 1).
- `c` — Birthday card: Required on this profile (R04, step 1, reward 1).
- `d` — Tasting sample: Untested; may be required or not (R04, steps 1–4).
- `e` — Decorative ribbon: Untested; may be required or not (R04, steps 1–4).
- `f` — Extra cushioning pad: Untested; may be required or not (R04, steps 1–4).
- `x` — Brand sticker: Untested; may be required or not (R04, steps 1–4).
- `y` — Coaster: Untested; may be required or not (R04, steps 1–4).

**What the failure establishes:** R04 sealed exactly one each of `a`, `b`, and `c` and failed (step 4 and terminal outcome). All three were required, with no extras or duplicates, so **at least one of `d`, `e`, `f`, `x`, and `y` was missing**. Each is individually unresolved, but excluding all five is ruled out for this profile. There is no successful comparison to identify a specific missing unit or show that only one was missing.

**Limits:** For `a`, `b`, and `c`, “never required” is ruled out; “always required” and conditions on one or two attributes that are true on this profile remain possible. For each untested item, always, never, and conditional rules remain individually possible, subject to the missing-item constraint. R04 does not identify which attributes govern any item.

## Packing and sealing

Read the current order attributes and determine the required IDs before packing. Use `pack(item)` once per required ID, in any order. Check the box and remaining calls after each action: `ok: true` confirms placement, not that the item was needed. Items cannot be removed, and live rewards are hidden. Reserve one call for `seal({})`; use it only when the box contains exactly one of every required item and nothing else. For the recorded profile, do not treat `a`, `b`, and `c` alone as complete.
</trajectory_skill>

<trajectory_skill id="R05">
# Gift-box packing — provisional skill

**Recorded profile (R05):** Birthday, first order, gift wrapping, and courier delivery were all Yes; store membership was No. Apply the following findings to that profile only.

- `a` — Tea: **Required** (R05 step 6, reward 1).
- `b` — Cookies: **Required** (R05 step 3, reward 1).
- `c` — Birthday card: **Required** (R05 step 5, reward 1).
- `d` — Tasting sample: **Unknown** (never packed in R05; no reward label).
- `e` — Decorative ribbon: **Required** (R05 step 1, reward 1).
- `f` — Extra cushioning pad: **Required** (R05 step 2, reward 1).
- `x` — Brand sticker: **Exclude** (R05 step 4: the first copy was placed successfully but earned 0).
- `y` — Coaster: **Unknown** (never packed in R05; no reward label).

**What remains uncertain:** R05’s sealed box failed at step 7. The extra `x` alone was enough to make it incorrect, so failure does not establish whether `d` or `y` was missing. There is no successful same-profile box for comparison, and removing `x` is not proven sufficient. The five required items cannot be *never* required, but each could be always required or follow a condition on one or two attributes. Conversely, `x` cannot be *always* required, but could be never required or required on another profile. Both constant and conditional rules remain possible for `d` and `y`.

**Procedure:** Read the five order attributes and determine inclusion separately for each shelf ID before packing. Use `pack(item)` once per required ID, in any order. Check the returned box quantities and reserve one call for `seal({})`; seal only when the box contains exactly one of each required item and nothing else. A successful `pack` confirms placement, not necessity. Items cannot be removed, and live rewards are hidden, so don’t use packing to test uncertain items.
</trajectory_skill>

<trajectory_skill id="R06">
# Provisional gift-packing skill

**Verified profile:** R06 started with `birthday=true`, `member=true`, `first_order=true`, `gift_wrap=false`, and `courier=true`. The rules for other profiles are untested.

## Item applicability

- `a` (Tea): Required on this profile (R06 step 3, reward 1).
- `b` (Cookies): Required on this profile (R06 step 4, reward 1).
- `c` (Birthday card): Required on this profile (R06 step 2, reward 1).
- `d` (Tasting sample): Required on this profile (R06 step 1, reward 1).
- `e` (Decorative ribbon): Unresolved on this profile (R06 step 5; not packed).
- `f` (Extra cushioning pad): Unresolved on this profile (R06 step 5; not packed).
- `x` (Brand sticker): Unresolved on this profile (R06 step 5; not packed).
- `y` (Coaster): Unresolved on this profile (R06 step 5; not packed).

R06 step 5 sealed exactly one each of `a`, `b`, `c`, and `d`, but `task_success` was false. Since all four earned reward 1, **at least one of `e`, `f`, `x`, or `y` was required**. No particular omission is identified: any nonempty subset of those four remains possible. There is no successful same-profile box for a one-unit comparison. For `a`–`d`, “never required” is ruled out, but “always required” and conditions using at most two attributes remain possible. No exact inclusion rule is established for any item.

## Packing and sealing

Read the five order attributes and use matching evidence to determine the required set before packing. In an open session, call `pack(item)` once per required shelf ID, in any order. Check the returned box and `calls_left`; `ok: true` confirms placement, not that the item belongs. Items cannot be removed, and repeat calls add copies. Reserve one call for `seal({})` and use it only when the box contains exactly one of each required item and no extras. On the R06 profile, do not treat the four confirmed items as a complete box.
</trajectory_skill>

<trajectory_skill id="R07">
## Provisional skill: Pack and seal a gift box

**Verified profile:** `birthday=false`, `member=false`, `first_order=true`, `gift_wrap=true`, `courier=true` (R07 initial order). R07 step 5 sealed exactly one each of `a`, `b`, `e`, and `f` with `task_success=true`. Apply the decisions below to that profile; the conditions listed as possibilities are not established rules.

| Item | Applicability and evidence |
|---|---|
| `a` Tea | **Include.** R07 steps 1 and 5. Always required and courier-only are both possible; never required is ruled out. |
| `b` Cookies | **Include.** R07 steps 4 and 5. Always required and first-order-only are both possible; never required is ruled out. |
| `c` Birthday card | **Omit.** Absent from R07 step 5. Birthday-only and never required are both possible; always required is ruled out. |
| `d` Tasting sample | **Omit.** Absent from R07 step 5. Never required or required only for members placing their first order are both possible; `first_order` alone is ruled out because it was true. |
| `e` Decorative ribbon | **Include.** R07 steps 2 and 5. Gift-wrap-only, gift wrap plus courier, and always required are all possible; never required is ruled out. |
| `f` Extra cushioning pad | **Include.** R07 steps 3 and 5. Courier-only, courier plus gift wrap, and always required are all possible; never required is ruled out. |
| `x` Brand sticker | **Omit.** Absent from R07 step 5. Member-only and never required are both possible; always required is ruled out. |
| `y` Coaster | **Omit.** Absent from R07 step 5. Pickup-only and never required are both possible; always required is ruled out. |

**Procedure:** Read the five order attributes and decide each item independently. For the verified profile, call `pack(item)` once for each of `a`, `b`, `e`, and `f`, in any order. Check `box` after each call: `ok: true` confirms placement, not that the item belongs. Live rewards are hidden, and items cannot be removed. Reserve one call for `seal({})`; use it only while `status` is `open` and the box contains exactly one of each required item and nothing else.

**Uncertainty:** R07 is the only record. The four first packs earned 1 each; the four omitted items have no step rewards, so their exclusion follows from the successful final box. There is no failed attempt to compare, and no inclusion decision is established for a different profile.
</trajectory_skill>

<trajectory_skill id="R08">
# Gift-packing skill — provisional

**Verified profile:** `birthday=true`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=true`. R08 step 5 sealed a successful box containing exactly one each of `a`, `b`, `c`, and `f`. The following decisions are confirmed only for that profile.

- `a` (Tea): **Include one.** R08 step 1 earned 1. Always required and conditional rules such as `not first_order` both fit.
- `b` (Cookies): **Include one.** R08 step 3 earned 1. Always required and conditional rules such as `not member` both fit.
- `c` (Birthday card): **Include one.** R08 step 4 earned 1. A `birthday` rule fits, but so do an always-required rule and a rule requiring both `birthday` and `courier`.
- `d` (Tasting sample): **Omit.** Absent from R08’s successful step 5 box. Never required, `member`, and `first_order` all fit.
- `e` (Decorative ribbon): **Omit.** Absent from R08’s successful step 5 box. Never required and a `gift_wrap` rule both fit.
- `f` (Extra cushioning pad): **Include one.** R08 step 2 earned 1. A `courier` rule fits, but so do an always-required rule and a rule requiring both `courier` and `birthday`.
- `x` (Brand sticker): **Omit.** Absent from R08’s successful step 5 box. Never required and a `member` rule both fit.
- `y` (Coaster): **Omit.** Absent from R08’s successful step 5 box. Never required and a `not courier` rule both fit.

**What remains unknown:** R08 rules out *never required* for `a`, `b`, `c`, and `f`, and *always required* for `d`, `e`, `x`, and `y`. It does not identify which attributes control any item. The example rules above are untested on other profiles; other rules using at most two attributes may also fit. No failed attempt was supplied for a same-profile quantity comparison.

**Procedure:** Read the order attributes and determine the required items before packing. For the verified profile, call `pack(item)` once each for `a`, `b`, `c`, and `f`, in any order. For other profiles, use additional evidence rather than treating the example rules as established. Check the returned `box` after each call: `ok: true` confirms placement, not necessity. Items cannot be removed. Reserve one call and call `seal({})` only while the session is open and the box contains exactly one of each required item and nothing else.
</trajectory_skill>

<trajectory_skill id="R09">
# Gift-packing skill — provisional

**Verified profile:** `birthday=false`, `member=false`, `first_order=true`, `gift_wrap=true`, `courier=false` (R09 initial order). R09 sealed successfully with exactly one each of `a`, `b`, and `e` (step 4 and terminal outcome).

## Item applicability

- `a` (Tea): Include one. First pack earned 1 (R09 step 2).
- `b` (Cookies): Include one. First pack earned 1 (R09 step 1).
- `c` (Birthday card): Omit. Absent from the successful box (R09 step 4).
- `d` (Tasting sample): Omit. Absent from the successful box even though `first_order=true` (R09 step 4).
- `e` (Decorative ribbon): Include one. First pack earned 1 (R09 step 3).
- `f` (Extra cushioning pad): Omit. Absent from the successful box (R09 step 4).
- `x` (Brand sticker): Omit. Absent from the successful box (R09 step 4).
- `y` (Coaster): Omit. Absent from the successful box (R09 step 4).

## Packing and sealing

Read all five attributes. For the verified profile, call `pack(item)` once for each of `a`, `b`, and `e`, in any order. Check `ok`, `box`, `status`, and `calls_left` after each call. Packing is irreversible: don’t add duplicates or use live calls to test inclusion. Reserve one call and use `seal({})` only when the open box contains exactly the required items. A successful `pack` confirms placement, not eligibility.

## What remains uncertain

R09 rules out **never required** for `a`, `b`, and `e`, and **always required** for `c`, `d`, `f`, `x`, and `y`. For each item, the opposite constant rule and conditional rules matching the observed profile remain possible. For example, `e` being required whenever `gift_wrap=true` is untested beyond R09; `d` being required whenever `first_order=true` is contradicted by R09. There is no failed attempt to compare, and no other profile is verified.
</trajectory_skill>

<trajectory_skill id="R10">
# Provisional gift-packing skill

**Verified profile:** `birthday=true`, `member=true`, `first_order=false`, `gift_wrap=true`, `courier=true` (R10 initial order). The successful seal confirms exactly one each of `a`, `b`, `c`, `e`, and `f`, and none of `d`, `x`, or `y` (R10 step 6, `task_success=true`).

## Item applicability

- `a` — Tea: include one on this profile (R10 steps 2, 6). Always required and member-only are both consistent.
- `b` — Cookies: include one (R10 steps 5, 6). Always required and returning-customer-only are both consistent.
- `c` — Birthday card: include one (R10 steps 4, 6). `birthday` and `birthday AND member` are both consistent.
- `d` — Tasting sample: omit (R10 step 6). Never required and first-order-only are both consistent.
- `e` — Decorative ribbon: include one (R10 steps 1, 6). `gift_wrap` and `gift_wrap AND courier` are both consistent.
- `f` — Extra cushioning pad: include one (R10 steps 3, 6). `courier` and `courier AND gift_wrap` are both consistent.
- `x` — Brand sticker: omit (R10 step 6). Never required and non-member-only are both consistent.
- `y` — Coaster: omit (R10 step 6). Never required and pickup-only are both consistent.

**Uncertainty:** The alternatives above are examples, not established rules. R10 rules out any condition that reverses an item’s inclusion on this profile, including “never” for included items and “always” for omitted items. It does not determine inclusion on other profiles. No failed attempt was supplied for a same-profile quantity comparison.

## Pack and seal

For the verified profile, call `pack(item)` once for each of `a`, `b`, `c`, `e`, and `f`, in any order. Check the updated `box` after each call: `ok=true` confirms placement, not that the item belongs. Items cannot be removed, so avoid duplicates and reserve one call for sealing. When the open box contains exactly the required quantities and nothing else, call `seal({})`.
</trajectory_skill>

<trajectory_skill id="R11">
# Gift-box packing — provisional skill

**Recorded profile (R11):** `birthday=false`, `member=true`, `first_order=true`, `gift_wrap=false`, `courier=true`. The decisions below apply to this profile only. Evaluate each item independently; examples of possible rules are not established rules.

- **`a` (Tea):** Include one. Its first pack earned 1 (R11 step 2). Always required and member-only are both possible.
- **`b` (Cookies):** Include one. Its first pack earned 1 (R11 step 1). Always required and first-order-only are both possible.
- **`c` (Birthday card):** Unknown. It was never packed (R11 steps 1–6). A birthday-only rule would exclude it here, but it could have been a required omission.
- **`d` (Tasting sample):** Include one. Its first pack earned 1 (R11 step 5). Both `first_order` and `member AND first_order` fit.
- **`e` (Decorative ribbon):** Unknown. It was never packed (R11 steps 1–6). A gift-wrap-only rule would exclude it here, but it could have been a required omission.
- **`f` (Extra cushioning pad):** Include one. Its first pack earned 1 (R11 step 4). Both `courier` and `courier AND NOT gift_wrap` fit.
- **`x` (Brand sticker):** Exclude. Its first pack succeeded but earned 0 (R11 step 3), ruling out both inclusion on this profile and an always-required rule. Never required and pickup-only are both possible.
- **`y` (Coaster):** Unknown. It was never packed (R11 steps 1–6), so either inclusion or exclusion is possible here.

**Failure evidence:** R11 step 6 sealed a box containing one each of `a`, `b`, `d`, `f`, and `x`; `task_success` was false. The extra `x` is a confirmed error, but without a successful same-profile box, it is unknown whether removing `x` alone would have fixed the result.

**Procedure:** Read the five attributes and use any additional records to resolve unknowns. Keep only item rules consistent with the labeled examples and involving at most two attributes; do not treat an unpacked item in a failed episode as a negative example. Call `pack(item)` once per required ID, in any order, checking the updated box after each call. A successful call confirms placement, not eligibility; live rewards are hidden. Items cannot be removed, so don’t use packing to test a guess. Reserve one call and use `seal()` with `{}` only when the box contains exactly one of every required item and nothing else.
</trajectory_skill>

<trajectory_skill id="R12">
# Gift-box packing: provisional skill

**Verified profile:** `birthday=true`, `member=true`, `first_order=true`, `gift_wrap=true`, `courier=false` (counter pickup). **R12, step 6** sealed a box with exactly one each of `a`, `b`, `c`, `d`, and `e`; `task_success=true`.

## Item applicability

- `a` — Tea: include one (R12 step 4, reward 1). Always required and member-only both fit.
- `b` — Cookies: include one (R12 step 5, reward 1). Always required and first-order-only both fit.
- `c` — Birthday card: include one (R12 step 1, reward 1). Birthday-only and birthday-plus-gift-wrap both fit.
- `d` — Tasting sample: include one (R12 step 2, reward 1). First-order-only and first-order-member-only both fit.
- `e` — Decorative ribbon: include one (R12 step 3, reward 1). Gift-wrap-only and gift-wrap-with-pickup both fit.
- `f` — Extra cushioning pad: omit (R12 step 6, correct box without it). Never required and courier-only both fit.
- `x` — Brand sticker: omit (R12 step 6, correct box without it). Never required and nonmember-only both fit.
- `y` — Coaster: omit (R12 step 6, correct box without it). Never required and repeat-order-only both fit.

**Limits:** The alternatives above are examples, not inferred rules. R12 rules out “never required” for `a`–`e` and “always required” for `f`, `x`, and `y`. It does not determine any item's inclusion on a different profile. The omitted items have no pack-step rewards; their exclusion follows from the successful seal. No failed attempt was supplied for comparison.

## Pack and seal

Read all five attributes. For the verified profile, call `pack(item)` once for each of `a`, `b`, `c`, `d`, and `e`, in any order. For other profiles, use additional same-store evidence rather than assuming an untested rule. Check the returned box after each call: `ok=true` confirms placement, not that the item was required. Duplicates cannot be removed. Reserve one of the 12 calls for `seal`; once the open box contains exactly one of every required item and nothing else, call `seal` with `{}`.
</trajectory_skill>

<trajectory_skill id="R13">
# Gift-box packing — provisional skill

**Applicability:** The only recorded profile is R13: `birthday=false`, `member=true`, `first_order=true`, `gift_wrap=true`, `courier=true` (R13 initial). The evidence establishes item requirements for that profile only.

- `a` (Tea): **Include.** First pack earned 1 (R13 step 6).
- `b` (Cookies): **Include.** First pack earned 1 (R13 step 1).
- `c` (Birthday card): **Unknown.** Never packed (R13 steps 1–7). A birthday-only rule would exclude it here; a member-only rule would include it. Neither is established.
- `d` (Tasting sample): **Include.** First pack earned 1 (R13 step 2).
- `e` (Decorative ribbon): **Include.** First pack earned 1 (R13 step 4).
- `f` (Extra cushioning pad): **Include.** First pack earned 1 (R13 step 5).
- `x` (Brand sticker): **Exclude.** Its first pack succeeded but earned 0 (R13 step 3), so it was not required on this profile.
- `y` (Coaster): **Unknown.** Never packed (R13 steps 1–7); both inclusion and exclusion remain possible.

**What the failed seal establishes:** R13 step 7 sealed the box, but `task_success=false`. The extra `x` is a confirmed error. No successful same-profile box was recorded, so removing `x` alone is an untested fix: `c`, `y`, both, or neither could also be required. No global rule is established. For `a`, `b`, `d`, `e`, and `f`, always-required and conditional rules remain possible; for `x`, never-required and conditional rules remain possible.

**Procedure:** Read the five order attributes and evaluate each item separately against the available evidence. Check proposed rules against both positive and negative examples, using at most two attributes per item. Treat `ok` as placement confirmation, not proof of inclusion. Once the required set is resolved, use `pack(item)` once per required ID in any order. Packs cannot be undone, and live rewards are hidden. Check that the box is open and contains exactly one of each required item and nothing else. Reserve one of the 12 calls for `seal({})`.
</trajectory_skill>

<trajectory_skill id="R14">
## Provisional skill: Pack and seal a gift box

**Verified profile:** `birthday=true`, `member=false`, `first_order=false`, `gift_wrap=true`, `courier=false` (pickup), from R14’s initial order.

### Item applicability

- `a` — Tea: Required on this profile (R14 step 2, first pack earned 1).
- `b` — Cookies: Unknown on this profile; not packed (R14 steps 1–4).
- `c` — Birthday card: Required on this profile (R14 step 3, first pack earned 1).
- `d` — Tasting sample: Unknown on this profile; not packed (R14 steps 1–4).
- `e` — Decorative ribbon: Required on this profile (R14 step 1, first pack earned 1).
- `f` — Extra cushioning pad: Unknown on this profile; not packed (R14 steps 1–4).
- `x` — Brand sticker: Unknown on this profile; not packed (R14 steps 1–4).
- `y` — Coaster: Unknown on this profile; not packed (R14 steps 1–4).

**What the failure establishes:** R14 step 4 sealed exactly one each of `a`, `c`, and `e`, but `task_success` was false. All three were required and there were no duplicates, so **at least one of `b`, `d`, `f`, `x`, or `y` was missing**. Any one of those candidates could be required or not; only their joint exclusion is ruled out. No matching successful box identifies the missing item or items. This profile rules out “never required” for `a`, `c`, and `e`, but cannot distinguish “always required” from an attribute-based rule that is true here.

### Packing procedure

Read the order attributes and establish the full required set before packing. R14 alone does not establish that set, even for its own profile. Once the set is known, call `pack(item)` once per required shelf ID in any order. Check the box after each call: `ok: true` confirms placement, not eligibility, and extra units cannot be removed. Reserve one of the 12 calls for `seal({})`; seal only when the open box contains exactly one of every required item and nothing else.
</trajectory_skill>

<trajectory_skill id="R15">
# Gift-box packing — provisional skill

**Recorded profile (R15):** `birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=true`. The evidence below applies to this profile; it does not establish a general inclusion rule for any item.

## Item applicability

- `a` — Tea: **required** (R15 step 4, reward 1).
- `b` — Cookies: **required** (R15 step 1, reward 1).
- `c` — Birthday card: **unknown**; never packed (R15 steps 1–5).
- `d` — Tasting sample: **exclude**; its first successful pack earned 0 (R15 step 3).
- `e` — Decorative ribbon: **unknown**; never packed (R15 steps 1–5).
- `f` — Extra cushioning pad: **required** (R15 step 2, reward 1).
- `x` — Brand sticker: **unknown**; never packed (R15 steps 1–5).
- `y` — Coaster: **unknown**; never packed (R15 steps 1–5).

**What remains unresolved:** The sealed box `[b, f, d, a]` failed (R15 step 5 and terminal outcome). The extra `d` is a confirmed error, but removing it might not be enough: one or more unpacked items could also be required. There is no successful same-profile box to compare. For `a`, `b`, and `f`, “never required” is ruled out, but “always required” and conditional rules using at most two attributes remain possible. For `d`, “always required” is ruled out, but “never required” and conditional rules that exclude it here remain possible. The four unpacked items have no inclusion label.

## Pack and seal

Read the current order attributes and use the available evidence to determine each item separately. Don’t treat an unknown item as excluded or carry a profile-specific decision over to a different profile without evidence. Once the required set is known, call `pack(item)` once per required ID in any order. Check `ok`, `box`, and `calls_left` after each call: placement does not prove the item belongs, and units cannot be removed. Reserve one call for `seal({})`; submit only when the box is open and contains exactly one of each required item and nothing else.
</trajectory_skill>

<trajectory_skill id="R16">
# Gift packing — provisional skill

**Verified profile (R16):** `birthday=false`, `member=true`, `first_order=true`, `gift_wrap=true`, `courier=false` (pickup). The successful sealed box contained exactly one each of `a`, `b`, `d`, and `e` (R16 step 5 and `task_success=true`).

## Item applicability

- `a` — Tea: **Include** on this profile (R16 steps 3 and 5).
- `b` — Cookies: **Include** on this profile (R16 steps 2 and 5).
- `c` — Birthday card: **Omit** on this profile (R16 step 5).
- `d` — Tasting sample: **Include** on this profile (R16 steps 1 and 5).
- `e` — Decorative ribbon: **Include** on this profile (R16 steps 4 and 5).
- `f` — Extra cushioning pad: **Omit** on this profile (R16 step 5).
- `x` — Brand sticker: **Omit** on this profile (R16 step 5).
- `y` — Coaster: **Omit** on this profile (R16 step 5).

## Procedure

Read all five attributes and determine the required items before packing. Starting from an empty box, call `pack` once per required item, in any order. Check `box`, `status`, and `calls_left` after each call: `ok: true` confirms placement, not eligibility, and items cannot be removed. Reserve one call for `seal({})`; seal only when the open box contains exactly one of each required item and nothing else.

## Unresolved rules

R16 rules out any rule that omits `a`, `b`, `d`, or `e` **on this profile**, or includes `c`, `f`, `x`, or `y` on it. It does not distinguish “always include” from a matching condition for the included items (for example, `d` only on first orders), or “never include” from a condition that is false here for the omitted items (for example, `f` only for courier delivery). For each item, any allowed rule using at most two attributes that agrees with this profile remains possible. There are no other profiles or failed attempts to narrow those alternatives.
</trajectory_skill>

<trajectory_skill id="R17">
## Provisional skill: Pack and seal a gift box

**Confirmed profile (R17):** `birthday=true`, `member=false`, `first_order=false`, `gift_wrap=true`, `courier=true`. The successful seal at step 6 establishes that this profile requires exactly one each of `a`, `b`, `c`, `e`, and `f`, and nothing else.

### Item applicability

- `a` — Tea: **Include** on this profile (R17 step 4, reward 1). Always required and birthday-only are both possible.
- `b` — Cookies: **Include** (R17 step 3, reward 1). Always required and nonmember-only are possible; members-only is ruled out.
- `c` — Birthday card: **Include** (R17 step 1, reward 1). Birthday-only is possible, but so is always required.
- `d` — Tasting sample: **Omit** (R17 step 6). First-order-only and never required are both possible.
- `e` — Decorative ribbon: **Include** (R17 step 5, reward 1). Gift-wrap-only and always required are both possible.
- `f` — Extra cushioning pad: **Include** (R17 step 2, reward 1). Courier-only and always required are both possible.
- `x` — Brand sticker: **Omit** (R17 step 6). Members-only and never required are both possible.
- `y` — Coaster: **Omit** (R17 step 6). Pickup-only and never required are both possible.

The included items cannot be *never required*, and the omitted items cannot be *always required*. The omissions are established by the successful final box, not by step rewards: `d`, `x`, and `y` were never packed. No failed attempt or other profile was supplied. Other one- or two-attribute rules that agree with R17 remain possible; none of the example rules above is established for a different profile.

### Procedure

Read all five order attributes and decide inclusion independently for each item. For the confirmed profile, call `pack(item)` once for each of `a`, `b`, `c`, `e`, and `f`, in any order. Check the box after each call: `ok: true` confirms placement, not that the item belongs, and extras cannot be removed. Reserve one of the 12 calls and use `seal()` with `{}` only when the open box contains exactly one of every required item and no extras.
</trajectory_skill>

<trajectory_skill id="R18">
# Gift-box packing — provisional skill

**Recorded profile (R18):** `birthday=true`, `member=false`, `first_order=true`, `gift_wrap=true`, `courier=false` (pickup).

### Item applicability

- `a` (Tea): Required on this profile; first pack earned 1 (R18 step 2).
- `b` (Cookies): Required on this profile; first pack earned 1 (R18 step 3).
- `c` (Birthday card): Required on this profile; first pack earned 1 (R18 step 1).
- `d` (Tasting sample): Undetermined; not packed (R18 steps 1–4).
- `e` (Decorative ribbon): Undetermined; not packed (R18 steps 1–4).
- `f` (Extra cushioning pad): Undetermined; not packed (R18 steps 1–4).
- `x` (Brand sticker): Undetermined; not packed (R18 steps 1–4).
- `y` (Coaster): Undetermined; not packed (R18 steps 1–4).

**What the failure establishes:** R18 step 4 sealed one each of `a`, `b`, and `c`, but `task_success` was false. The rewarded packs rule out an unwanted item or duplicate as the cause in this box. At least one of `d`, `e`, `f`, `x`, or `y` was missing. Any nonempty subset of those five is consistent with the record; no individual omission is established. This single profile does not distinguish an always-required item from one whose condition is true here, or establish a never-required item.

### Packing and sealing

Read the current order and evaluate each item separately using any additional evidence; do not treat an untested item as excluded or replay R18 as a complete recipe. Use `pack(item)` once per required ID, in any order. Check the returned box and calls remaining after each call: `ok=true` confirms placement, not correctness, and items cannot be removed. Reserve one call for `seal({})` and use it only when the box contains exactly one of each required item and nothing else.
</trajectory_skill>

<trajectory_skill id="R19">
## Provisional gift-packing skill

**Recorded profile (R19):** `birthday=true`, `member=true`, `first_order=false`, `gift_wrap=false`, `courier=false`. The evidence establishes the following for that profile only:

- `a` (Tea): Required. Its first pack earned 1 (R19, step 2).
- `b` (Cookies): Required. Its first pack earned 1 (R19, step 3).
- `c` (Birthday card): Required. Its first pack earned 1 (R19, step 4).
- `d` (Tasting sample): Unknown. It was never packed (R19, steps 1–5).
- `e` (Decorative ribbon): Unknown. It was never packed (R19, steps 1–5).
- `f` (Extra cushioning pad): Exclude. Its first successful pack earned 0 (R19, step 1).
- `x` (Brand sticker): Unknown. It was never packed (R19, steps 1–5).
- `y` (Coaster): Unknown. It was never packed (R19, steps 1–5).

**What remains unresolved:** R19 sealed `[f, a, b, c]` at step 5 and failed. The extra `f` was a confirmed error, but the record does not show whether it was the only error. A box with just `[a, b, c]` was not tested; any subset of `d`, `e`, `x`, and `y` could also be required. There is no successful same-profile box to compare. The evidence rules out “never required” for `a`, `b`, and `c`, and “always required” for `f`. It does not distinguish the remaining constant rules from conditions on at most two attributes that give the same result on this profile.

**Procedure:** Read the five order attributes and determine each item’s inclusion separately. Use matching successful records to verify exact quantities when available; do not treat an untested item as excluded. While the box is open, call `pack(item)` once per required ID, in any order. Check the updated box after each call: `ok: true` confirms placement, not correctness, and items cannot be removed. Reserve one call for `seal({})` and seal only after checking that the box contains exactly one of each required item and no extras.
</trajectory_skill>

<trajectory_skill id="R20">
# Gift-box packing skill — provisional

**Verified profile:** `birthday=false`, `member=false`, `first_order=true`, `gift_wrap=false`, `courier=true` (R20 initial observation). The successful sealed box contained exactly one each of `a`, `b`, and `f` (R20 step 4, `task_success=true`).

## Item applicability

- `a` — Tea: Include one on this profile (R20 steps 1, 4). Always including it and including it only on first orders both fit.
- `b` — Cookies: Include one on this profile (R20 steps 2, 4). Always including it and including it only for nonmembers both fit.
- `c` — Birthday card: Omit on this profile (R20 step 4). Never including it and including it only for birthdays both fit.
- `d` — Tasting sample: Omit on this profile (R20 step 4). Never including it and including it only for returning customers both fit.
- `e` — Decorative ribbon: Omit on this profile (R20 step 4). Never including it and including it only when gift wrapping is requested both fit.
- `f` — Extra cushioning pad: Include one on this profile (R20 steps 3, 4). Always including it and including it only for courier orders both fit.
- `x` — Brand sticker: Omit on this profile (R20 step 4). Never including it and including it only for members both fit.
- `y` — Coaster: Omit on this profile (R20 step 4). Never including it and including it only for pickup orders both fit.

**Limits:** R20 rules out any rule that changes an item’s inclusion on this profile. Other profiles are untested; one- and two-attribute rules that agree here remain possible. Steps 1–3 each earned 1, confirming the first units were required; `ok=true` alone confirms placement, not necessity. The omitted items had no step labels; their exclusion follows from the successful seal. No failed attempt was supplied for comparison.

## Packing and sealing

Read all five attributes before packing. For the verified profile, use `pack(item)` once each for `a`, `b`, and `f`, in any order. For a different profile, do not assume this list applies. Check the box after each call: additions cannot be undone. Reserve one of the 12 calls for `seal()` with `{}`, and seal only when the open box contains exactly one of each required item and nothing else.
</trajectory_skill>