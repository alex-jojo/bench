---
name: infer-and-draft-onboarding-sections
description: |
  Infer onboarding section requirements from historical evidence, then draft and submit the letter using the current work order’s exact values.
---

# Infer and Draft Onboarding Sections

## Purpose

Determine which sections belong in an onboarding letter independently of whether their fields were written correctly. Use validated historical evidence to infer the fixed policy before making irreversible writes.

## When to Use

Use for onboarding work orders with a section catalog, a reference sheet, and historical attempts that expose step rewards or final task success. A matching successful profile gives the exact section set; combine evidence across profiles to decide other cases.

## Inputs / Expected Context

- Current work order with five Boolean attributes, in this order: `cohort_training` (will attend), `company_equipment` (company will issue equipment), `cross_city_move` (moving from another city), `support_requested` (requested relocation support), and `normally_remote` (usually works remotely, rather than on site).
- Current section catalog and reference strings. Known fields: `a`: `position`, `start_date`; `b`: `contact_name`, `contact_email`; `c`: `training_session`, `training_date`; `d`: `handover_method`, `handover_date`; `e`: `relocation_contact`, `relocation_deadline`; `f`: `access_slot`; `x`: `referral_code`; `y`: `benefit_name`. Check against the supplied catalog.
- Historical profiles, writes, rewards, final drafts, and `task_success`. Each attempt is a separate episode. When attempts share a work order, compare both section IDs and field strings.

## Workflow

1. **Label historical evidence.** A write earning `reward: 1` confirms that the section was required and its first appended copy had all fields correct. A write earning `0` confirms exclusion only if it was accepted, was the first appended copy of that section, and matched every field exactly. Wrong values, duplicates, rejected calls, and submission rewards do not label a section. A successful final draft establishes the exact required set, including exclusion of every omitted catalog section. Failure alone does not diagnose the error. If a failed draft contains only distinct, confirmed-correct required sections, at least one required section was missing, but the failure does not identify which.

2. **Use the verified evidence rows.** Bits follow the attribute order above; `1` means true. “Exact” labels every catalog section. Otherwise, `+` confirms inclusion, `−` confirms exclusion, and all unlisted sections are unresolved by that row.

   - R01 / T09 · `01001`: `+a,b,d`; failed with only those correct sections, so at least one additional section was required.
   - R02 / T05 · `00101`: `+a,b,f`; `−x` (exact first copy using `REF-1122`).
   - R03 / T26 · `11010`: `+a,b,c,d`; zero-reward `a` was a duplicate.
   - R04 / T19 · `10011`: `+a,b,c`; the wrong `f.access_slot` leaves `f` unresolved by this row.
   - R05 / T10 · `01010`: `+a,b,d`; `−y`.
   - R06 / T21 · `10101`: `+a,b,c,f`; `−x`.
   - R07 / T23 · `10111`: exact `a,b,c,e,f`.
   - R08 / T03 · `00011`: exact `a,b,f`.
   - R09 / T14 · `01110`: exact `a,b,d,e`.
   - R10 / T07 · `00111`: exact `a,b,e,f`.
   - R11 / T25 · `11001`: exact `a,b,c,d,f`.
   - R12 / T30 · `11110`: exact `a,b,c,d,e`.
   - R13 / T28 · `11100`: exact `a,b,c,d`.
   - R14 / T18 · `10010`: exact `a,b,c`.
   - R15 / T20 · `10100`: exact `a,b,c`.
   - R16 / T11 · `01011`: `+a,b,d`; the wrong `f.access_slot` leaves `f` unresolved by this row.
   - R17 / T12 · `01100`: exact `a,b,d`.
   - R18 / T15 · `01111`: `+a,b,d,e,f`; `−x`.
   - R19 / T29 · `11101`: `+a,b,c,d,f`; zero-reward `a` was a duplicate.
   - R20 / T27 · `11011`: `+a,b,c,d`; the wrong `f.access_slot` leaves `f` unresolved by this row.

3. **Filter policy rules independently for each section.** Consider both constants and every Boolean rule over one or two attributes. Discard rules that contradict any confirmed inclusion or exclusion. Equivalent rules count as the same policy. If surviving rules agree on the current profile, use that decision even if they differ elsewhere. If they disagree, leave the decision unresolved and seek stronger evidence before writing. If none survive, recheck the profile, field comparisons, and labels.

   With the rows above, the surviving policies are unique: `a` and `b` are always required; `c` requires cohort training; `d` requires company equipment; `e` requires both a cross-city move and a support request; `f` requires normally remote work; `x` and `y` are never required. This combined result also accounts for R01’s missing section: `f`.

4. **Prepare the full write plan before acting.** Select the required IDs, then build each `fields` object with exactly the catalog keys and the current work order’s verbatim strings. Never carry historical values forward. Check that the plan fits within `calls_left` with one call reserved for submission. Starting from the empty draft, call `write_section(section, fields)` once per required section, in any order.

5. **Verify and submit.** After each write, check `ok`, the returned `draft`, `status`, and `calls_left`. A rejected write consumes a call but leaves the draft unchanged; correct its arguments and retry only if the draft is still open and the remaining budget covers the planned writes and submission. Once the open draft exactly matches the plan, call `submit` with `{}`.

## Verification

Before submitting, compare the complete draft against the inferred set and current reference: exactly one copy of every required ID, no extras, exactly the listed field keys, and exact string values. After submission, confirm `status: submitted`; do not infer the hidden grade from tool acceptance.

## Constraints / Guardrails

- Reference values are supplied even for excluded sections. Their presence does not imply inclusion.
- Live rewards are hidden. Do not probe applicability by writing sections. `ok: true` means the tool accepted the append, not that the section or its values were correct.
- Accepted copies cannot be edited or removed. A correct second copy does not repair a wrong first copy; it creates a duplicate and earns no credit.
- The 12-call limit includes rejections and submission. Only an open draft permits another action.

## Output

A submitted onboarding letter containing exactly one correct copy of each required section and no other sections.
