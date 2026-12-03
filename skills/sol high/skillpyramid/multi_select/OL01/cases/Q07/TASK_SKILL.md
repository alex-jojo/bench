# Infer Onboarding Section Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog sections the company requires for the current employee, then verify that the draft contains exactly one copy of each required section, no extras, and the exact catalog fields and current reference strings.

## Possible Strategies
Read the five Boolean flags in this order: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`. Use the full profile, not just the attribute emphasized in the request. Infer eligibility separately from field accuracy.

A successful historical draft for the same company and full profile establishes the exact required set; it does not supply values for a different work order. Otherwise, test each catalog section independently against the historical evidence. Consider both constants and every Boolean truth table over one or two flags, including negated and non-monotone rules. Discard rules that contradict a confirmed label. If the remaining rules agree on the current profile, use that decision even if they differ on other profiles. If they disagree, seek stronger evidence before appending the section. If no rules survive, recheck the flags, evidence labels, and policy scope.

## Retrieved Lessons
From `infer-and-draft-onboarding-sections`:

- A successful historical draft labels every catalog section: included sections are required, and omitted sections are not. In other episodes, reward `1` confirms inclusion. Reward `0` confirms exclusion only for an accepted first copy whose field names and values independently match that episode's catalog and reference. Rejections, duplicates, wrong values, and submission rewards do not establish exclusion. An unwritten section has no step label. Compare both IDs and field strings when attempts share a work order; failure alone does not locate the mistake.
- For the policy represented by the retrieved records, `a` and `b` are always required; `c` requires cohort training; `d` requires company equipment; `e` requires both a cross-city move and a relocation support request; `f` requires normally remote work; and `x` and `y` are never required. The retrieved successful profiles, in the flag order above, give these exact sets: `10111` → `abcef`; `00011` → `abf`; `01110` → `abde`; `00111` → `abef`; `11001` → `abcdf`; `11110` → `abcde`; `11100` → `abcd`; `10010` and `10100` → `abc`; `01100` → `abd`.
- Under that policy, the current profile `00100` requires only `a` and `b`: the move alone does not qualify for `e`. Treat this as a plan grounded in the retrieved records, not as live feedback. Check that the records apply to the current company's policy and that the current catalog matches before acting. The retrieved field mapping is `a`: `position`, `start_date`; `b`: `contact_name`, `contact_email`; `c`: `training_session`, `training_date`; `d`: `handover_method`, `handover_date`; `e`: `relocation_contact`, `relocation_deadline`; `f`: `access_slot`; `x`: `referral_code`; `y`: `benefit_name`.

## Execution Checklist
1. Identify the current company, work order, flags, reference strings, and draft. Use the current catalog as the authority for section IDs and field names. The supplied observation does not include a catalog or action space; prepare the plan without assuming any operation is available.
2. Resolve inclusion for every catalog section. For each required section, prepare exactly the listed keys with verbatim strings from the current work order. Do not reuse historical values or normalize dates, times, spelling, or punctuation.
3. Before any append, check the draft for existing copies and confirm the remaining budget covers all missing entries plus one call for submission. The episode allows 12 calls, including rejections and submission; only an open draft permits further action.
4. When applicable actions are available, check `ok`, `draft`, `status`, and `calls_left` after each attempt. On rejection, inspect the error and confirm the draft is unchanged before correcting the inputs. Retry only if the draft is open and the remaining budget still covers the plan and submission.
5. Before submission, compare the entire draft with the plan: every required ID appears once, no other IDs appear, and every field key and string matches. Section order does not matter. Verify the returned status is `submitted`; that status does not reveal the hidden grade.

## Cautions
Reference values exist even for excluded sections. Live rewards are hidden, and acceptance confirms only that an entry was appended, not that it belongs or is correct. Never append a section to test eligibility. An accepted wrong or extra copy cannot be edited or removed; appending a correct copy creates a duplicate rather than repairing the draft.

Current observations and environment feedback always override this skill.