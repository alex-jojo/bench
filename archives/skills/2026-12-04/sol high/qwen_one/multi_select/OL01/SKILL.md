# Onboarding letter skill

Read the five flags from the current work order. Use its reference sheet for field values, not to decide which sections apply: the sheet also lists values for excluded sections.

## Section rules

- **Always include `a`** (`position`, `start_date`) **and `b`** (`contact_name`, `contact_email`).
- **Include `c` iff `cohort_training` is true.** Copy `training_session` and `training_date`. Successful R07 and R10 differ only in training: R07 includes `c`; R10 omits it.
- **Include `d` iff `company_equipment` is true.** Copy `handover_method` and `handover_date`. Successful R13 and R15 differ only in equipment: R13 includes `d`; R15 omits it.
- **Include `e` iff both `cross_city_move` and `support_requested` are true.** Copy `relocation_contact` and `relocation_deadline`. R10 includes `e`; R08 differs only in the move flag and excludes it. R12 includes `e`; R13 differs only in the request flag and excludes it. R11 excludes it when both flags are false.
- **Include `f` iff `normally_remote` is true.** Copy `access_slot`. Successful R09 excludes `f`; R18 differs only in remote status and rewards the correct `f` despite failing overall with an extra `x`.
- **Never include `x`** (`referral_code`) **or `y`** (`benefit_name`). Correct first writes still earned 0 for `x` in R02, R06, and R18 and for `y` in R05.

**Why these rules are determinate:** Successful R07–R15 and R17 cover all four settings of every flag pair; all include `a` and `b` and omit `x` and `y`. The matched comparisons above force the stated flags for `c`, `d`, `e`, and `f`. For `c`, `d`, and `f`, both values of every possible second flag are observed at each setting of the controlling flag: see R08/R17 vs. R04/R13 for `c`, R08/R15 vs. R09/R11 for `d`, and R14/R17 vs. R10/R11 for `f`. No alternative inclusion rule remains under the two-flag limit.

## Draft and submit

Write each required section once, with exactly the listed keys and verbatim strings from the current reference. Verify values before writing: `ok: true` means the write appended, not that it was correct. R04, R16, and R20 appended incorrect `access_slot` values and earned 0 for `f`; a second write would not repair them. R03 and R19 likewise earned 0 for duplicate `a` writes, without negating the rewarded first writes. A rejected write leaves the draft unchanged but consumes a call. Check the draft for omissions, extras, duplicates, and wrong values, and reserve one of the 12 calls for `submit({})`.