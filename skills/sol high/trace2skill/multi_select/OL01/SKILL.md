---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Evaluate each catalog ID independently. A successful final draft gives the exact required set and values: every absent catalog ID is excluded. A populated reference field does not establish applicability (R09–R10 succeeded without training). When attempts share a work order, compare literal field values as well as section IDs.

In a failed episode, reward 1 confirms that the section was required and its fields were correct. Reward 0 establishes exclusion only for an accepted first copy whose fields all match that episode's reference. Wrong values, duplicates, and rejected writes give no exclusion label. An unwritten section in a failed episode has no step label. Use `task_success` for whole-letter success, not the submission reward (R09–R10 and R12–R13 succeeded with submission reward 0).

For each ID, test always, never, and all Boolean rules using at most two of the five attributes. Discard rules that contradict confirmed labels. Use a decision when at least one rule survives and all surviving rules agree on the current profile. If none fit, recheck the facts and labels; if they disagree, seek a contrasting record rather than assuming exclusion. Do not guess unreported historical attributes.

Evidence below uses tuple order (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`); `?` means unreported. Each letter is a section ID.

Exact successful sets (all other catalog IDs excluded):
- R07 `(T,F,T,T,T)`: `a,b,c,e,f`; R08 `(?,?,F,T,T)`: `a,b,f`.
- R09 `(?,?,T,T,?)`: `a,b,d,e`; R10 `(?,?,T,T,?)`: `a,b,e,f`; R11 `(T,T,F,F,T)`: `a,b,c,d,f`.
- R12 `(?,?,T,T,?)`: `a,b,c,d,e`; R13 `(?,?,T,F,?)`: `a,b,c,d`; R14 `(?,?,F,T,?)`: `a,b,c`; R15: `a,b,c`; R17/T12 `(?,T,?,?,F)`: `a,b,d`.

Partial labels from failed drafts (only listed IDs are labeled):
- R01/T09 `(F,T,F,F,T)`: `a,b,d` required (steps 1–3); the draft with only those correct writes was incomplete.
- R02/T05 `(F,F,T,F,T)`: `a,b,f` required; `x` excluded (steps 1–4). R03/T26 `(T,T,F,T,F)`: `a,b,c,d` required (steps 1–4); step 5 duplicated `a`.
- R04/T19: `a,b,c` required (steps 1–3); the wrong `f.access_slot` in step 4 gives no label for `f`. R05/T10 `(F,T,F,T,F)`: `a,b,d` required; `y` excluded (steps 1–4, exact `book voucher`).
- R06/T21 `(T,F,T,F,T)`: `a,b,c,f` required; `x` excluded (steps 1–5). R16/T11 `(F,T,F,T,T)`: `a,b,d` required (steps 1–3); step 4 used the wrong `f.access_slot`.
- R18/T15 `(F,T,T,T,T)`: `a,b,d,e,f` required; `x` excluded (steps 1–6, exact `REF-3410`). R19/T29 `(T,T,T,F,T)`: `a,b,c,d,f` required (steps 1–5); step 6 duplicated `a`.
- R20/T27 `(T,T,F,T,T)`: `a,b,c,d` required (steps 1–4); step 5 used the wrong `f.access_slot`.

What the combined record establishes under the two-attribute limit:
- Training is sufficient for `c` (R03, R06, R08, R17, R19, R20); company equipment is sufficient for `d` (R03, R07, R18, R19); normally remote is sufficient for `f` (R02, R06, R11, R13, R18). These are not necessarily two-way rules. In particular, `f` was missing in R01 and was required in R16 and R20 despite their wrong payloads. R11 also rules out an on-site-only requirement for `d`.
- For `e`, both relocation flags are true in positive cases (R07, R09, R10, R12, R18). R13 excludes `e` with a move alone; R08 and R14 exclude it with a request alone; R11 excludes it with neither. AND is the only rule on those two flags that fits, but the directly recorded labels do not by themselves eliminate every rule using a different pair. Likewise, repeated inclusion of `a` or `b` does not alone prove an always rule.

## Procedure

Before writing, read the current work order and evaluate the entire catalog. Resolve applicability questions against the evidence and build a deduplicated list of required IDs. Several correct writes do not make a complete letter (R01). Never append a section to test applicability: the extras in R02, R05, R06, and R18 could not be removed.

Before each `write_section`, confirm that the ID is required and absent from the latest draft (R03 and R19 duplicated `a`). Use exactly the catalog field names and copy every string verbatim from the current work order, not a historical draft. Check timestamps and time-zone suffixes such as `UTC`; R04, R16, and R20 appended wrong `f.access_slot` values, while R07, R08, and R11 show correct first writes.

Inspect the returned draft after each call. `ok: true` means accepted, not correct. An accepted append is irreversible; do not add a second copy to repair it. A rejected call leaves the draft unchanged but costs a call. Retry only after correcting the payload, confirming the ID is still absent and the draft is open, and checking that enough calls remain to finish.

Reserve one of the 12 calls for `submit({})`. Before submitting, compare the returned draft with the plan and the current work order: exactly one copy of every required ID, no extras, and exact field names and values. This is the workflow demonstrated by R07–R15 and R17.
