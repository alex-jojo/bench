<trajectory_skill id="R01">
## Provisional skill: infer section requirements from step rewards

**Confirmed for this profile.** In R01 (work order T09), cohort training, cross-city move, and relocation support requested were false; company equipment and normally remote were true. The first writes of `a` (`position`, `start_date`), `b` (`contact_name`, `contact_email`), and `d` (`handover_method`, `handover_date`) each returned `ok: true`, `reward: 1` (steps 1–3). Include all three for that flag profile, using the current work order’s values.

**Ruled out vs. untested.** R01 submitted exactly those three correct sections but had `task_success: false`. At least one required section was missing, so a policy that requires *only* `a`, `b`, and `d` for that profile is ruled out. No unwritten section was individually tested: the evidence neither identifies the missing section(s) nor establishes that any particular unwritten section should be excluded. Submission’s `reward: 0` is normal and adds no section-level evidence.

**Generalize cautiously.** Evaluate each section separately under the fixed policy of at most two attributes per section. For example, `d` could depend on equipment, depend on remote status, or be unconditional; R01 does not distinguish these. It does rule out any rule that would exclude `d` on the recorded profile. Do not treat reference values as evidence of inclusion. Before writing, check the catalog and exact current strings; append each required section once and reserve a call to submit.
</trajectory_skill>

<trajectory_skill id="R02">
## Onboarding letters: use confirmed section labels, not failed drafts

**Confirmed for R02 (work order T05):** Cohort training, company equipment, and support requested were false; cross-city move and normally remote were true.

- **Include `a`, `b`, and `f` for this flag combination.** Their first writes matched the reference and earned reward `1` (R02 steps 1–3).
- **Exclude `x` for this combination.** Its first write was accepted and used the exact reference code `REF-1122`, but earned `0` (R02 step 4). With no duplicate or field mismatch, that establishes that `x` was unneeded.
- **Leave every unwritten section unresolved.** The extra `x` is enough to explain the failed submission (R02 step 5; `task_success: false`), but removing it is not known to be sufficient. An unwritten section may still have been required.

**Generalize one section at a time.** Keep constant rules and rules using at most two flags that fit the evidence. For `a` and `b`, both always required and required only on a cross-city move still fit; never required does not. For `f`, always required, normally remote alone, and normally remote plus cross-city move all fit; company equipment alone does not. For `x`, never required and required only when support is requested both fit; always required does not. If compatible rules disagree on a new flag combination, the policy there is unresolved.

**Draft safely.** Reference values are available even for unneeded sections. Copy the current work order’s exact strings into the catalog’s exact fields, and append each selected section only once. Don’t use writes as probes: live rewards are hidden and accepted writes cannot be undone. Check the draft and reserve one call for `submit`.
</trajectory_skill>

<trajectory_skill id="R03">
## Onboarding letters: use first-copy rewards to infer requirements

**Confirmed for R03/T26:** With cohort training, company equipment, and relocation support requested, but no cross-city move and normally on-site work, include one copy each of `a`, `b`, `c`, and `d`. The first writes (R03 steps 1–4) matched the reference fields and each earned `reward: 1`.

**Exclude the duplicate, not the section.** The identical second `a` was accepted but earned `reward: 0` (R03 step 5). The submitted draft failed (step 6), so the rewarded writes did not make the letter correct. The duplicate was an error; the record does not establish that removing it would have been enough. No other section was written, so none was shown to be unneeded, and some may also have been missing.

**Keep policy hypotheses provisional.** For `a`–`d`, “never required” and any rule that predicts omission under these flags are ruled out. “Always required” remains possible but unproven. For example, `c` could depend on cohort training alone or on both cohort training and company equipment; `d` could depend on equipment alone or on equipment and normally working on site. R03 cannot distinguish these alternatives. It also cannot distinguish a support-request-only relocation rule from one that additionally requires a cross-city move, because the relocation section was not attempted.

**Before submitting:** Evaluate each candidate separately. Copy only its listed fields, verbatim from the current work order. Check the draft before writing: an accepted write appends a copy and cannot be undone. Reserve one call for `submit`.
</trajectory_skill>

<trajectory_skill id="R04">
# Provisional skill: Build the onboarding letter

**Apply the evidence only to the recorded flag pattern.** In R04 (work order T19), `cohort_training`, `support_requested`, and `normally_remote` were true; `company_equipment` and `cross_city_move` were false.

- **Include `a`, `b`, and `c` for that pattern.** R04 writes 1–3 each earned reward `1`, proving that the section was required and its fields were correct, even though the letter failed overall. This rules out “never required” for each section, but does not distinguish “always required” from a condition that holds for this pattern. In particular, `c` being required when `cohort_training` was true does not establish that training alone controls it.
- **`f` is unresolved; no section was shown to be excluded.** R04 write 4 was accepted but earned `0`: it used `2028-07-17 14:00 UTC` instead of T19’s `2027-10-04 11:00 UTC`. This rules out a correct `f` entry, not a required `f`. Both a required section with a wrong value and an unneeded extra section fit the observation. The failed submission does not distinguish them or establish that anything else was missing. Unwritten sections have no step labels.

For future orders, evaluate each catalog section independently, keeping any constant or at-most-two-attribute rule consistent with the evidence. Copy exactly the listed fields and their string values from the **current** work order. Check before writing: accepted entries cannot be edited or removed, and a second copy cannot repair a wrong first copy. Reserve one of the 12 calls to submit.
</trajectory_skill>

<trajectory_skill id="R05">
# Provisional skill: Select onboarding sections from evidence

For the exact flag profile in **R05 / T10**—no cohort training, company equipment issued, no cross-city move, relocation support requested, and usually on site—use these section decisions:

- **Include `a`, `b`, and `d`.** Their first writes copied the reference values and earned `reward: 1` (steps 1–3). The failed submission does not invalidate those writes.
- **Exclude `y`.** Its first write was accepted and copied `benefit_name` exactly, but earned `reward: 0` (step 4). Because it was neither rejected, duplicated, nor wrong-valued, `y` was not required for this profile. Its presence was enough to fail the letter.
- **Leave all unwritten sections unresolved.** The failed submission (step 5) does not show whether any required section was missing. A value on the reference sheet is not evidence that its section applies.

Evaluate each section independently under the fixed policy. R05 is consistent with `a` and `b` being unconditional or conditional, with `d` being unconditional, equipment-only, or requiring both equipment and no cross-city move, and with `y` being never required or required only for cohort attendees. Those alternatives are **untested**, not ruled out. By contrast, requiring a cross-city move for `d` or treating a support request as sufficient for `y` contradicts R05. No always/never rule is established.

Before writing, check the current flags, exact catalog field names, and current reference strings. Append each required section once; a later correct copy cannot repair a wrong append. Reserve one of the 12 calls for `submit`.
</trajectory_skill>

<trajectory_skill id="R06">
# Onboarding letters: provisional inclusion rules

**Scope:** R06 (work order T21) records one combination: cohort training, a cross-city move, and normally remote work; no company equipment and no relocation support request.

- **Include `a`, `b`, `c`, and `f` for this combination.** R06 steps 1–4 each earned reward 1, confirming that the section was required and its fields were correct.
- **Exclude `x` for this combination.** R06 step 5 accepted the first `x` with the exact reference `referral_code` but awarded 0. This rules out `x` being required here, not elsewhere.
- **Leave unwritten sections unresolved.** R06’s submission failed. The extra `x` alone explains the failure, so the outcome does not establish whether any required sections were also missing. Reference values for equipment, relocation, and benefits do not establish inclusion.

For a different flag combination, evaluate each section independently against the fixed policy of at most two relevant flags. R06 cannot distinguish always-required `a` or `b` from conditions true here; cohort training alone from cohort training **and** remote work for `c`; or remote work alone from remote work **and** a cross-city move for `f`. For `x`, both “never required” and “required when company equipment is issued” remain possible; “always required” is ruled out.

Before writing, check inclusion separately from field correctness. Copy the exact catalog fields and current reference strings, write each required section once, and reserve one call to submit. An accepted write is not proof of inclusion, and a successful append cannot be undone.
</trajectory_skill>

<trajectory_skill id="R07">
## Onboarding letters: provisional inclusion rules

**For the profile recorded in R07 (work order T23)**—cohort training yes, company equipment no, cross-city move yes, relocation support requested, normally remote yes—include exactly `a` (position/start date), `b` (contact), `c` (training), `e` (relocation), and `f` (access slot). Exclude every other catalog section, even if the reference supplies its fields. R07’s first five writes each earned `1`, and `task_success: true` confirms that the final draft was complete and exact. The omitted sections are ruled out for this profile by the successful draft, not by step rewards. The submit call’s `0` is normal.

**For other profiles, keep the rules provisional.** R07 rules out “never required” for the five included sections and “always required” for each omitted section. The reverse constants remain possible, as do conditional rules using at most two flags. For example, `e` could depend on the move alone, the request alone, either, or both; R07 has both flags true. The equipment section’s omission is consistent with requiring company equipment, but does not show what happens when equipment is issued. Likewise, `c` and `f` appearing does not establish that training or remote status alone controls them. No other flag profile is settled by R07.

**When drafting**, decide inclusion separately for each section. Copy exactly the catalog-listed fields and their string values from the current work order, not R07. Write each required section once and reserve one call to submit; appended copies cannot be edited or removed.
</trajectory_skill>

<trajectory_skill id="R08">
# Onboarding letters: match the recorded profile

For the profile in **R08 / T03**—no cohort training, no company equipment, no cross-city move, relocation support requested, and normally remote—write exactly `a`, `b`, and `f`. Their first writes each earned reward `1`, and the letter containing only those three sections passed after submission. That successful draft establishes that every other catalog section is excluded **for this profile**. The submission’s reward `0` is normal and does not contradict `task_success: true`.

**Keep the policy provisional.** For `a`, `b`, and `f`, “never required” is ruled out; “always required” and conditional rules that include this profile remain possible. For omitted sections, “always required” is ruled out, but “never required” and conditions that exclude this profile remain possible. For example, both “always include `f`” and “include `f` when normally remote” fit R08. A support request alone is not sufficient for a relocation section: T03 requested support and passed without it. Requiring a cross-city move, either alone or together with a support request, remains untested. Evaluate each section separately when flags differ, keeping only rules over at most two attributes that fit the evidence.

**Before writing**, verify the section set and copy exactly the catalog fields from the current work order, not the historical draft. Write each required section once and reserve one call for `submit`; accepted writes cannot be edited or removed.
</trajectory_skill>

<trajectory_skill id="R09">
## Provisional skill: Select onboarding sections from the recorded evidence

**Verified case.** In `R09` (work order `T14`), `cohort_training=false`, `company_equipment=true`, `cross_city_move=true`, `support_requested=true`, and `normally_remote=false`. The first writes of `a`, `b`, `d`, and `e` each earned reward `1`. The submitted draft contained exactly those four sections and had `task_success=true`. Include those four and omit every other catalog section for that flag combination. The successful final draft establishes the exclusions; omitted sections received no step labels, and submission’s reward `0` is normal.

**Limits of the evidence.** `R09` rules out “never required” for `a`, `b`, `d`, and `e`, and “always required” for every omitted section. It does not show that `a` or `b` is always required. For example, `d` could depend on equipment alone or on equipment plus normally working on site; `e` could depend on the move alone, the request alone, or both. An omitted section could be never required or required under a condition false in `R09`. No other flag combination is settled by this record.

**When drafting.** Decide inclusion separately for each section. For each included section, copy exactly its catalog fields and strings from the current work order; a reference value’s presence does not establish inclusion. Check before writing: appends cannot be edited or removed. Write each required section once and reserve one call to submit.
</trajectory_skill>

<trajectory_skill id="R10">
# Onboarding letter: provisional section rules

For work orders with **no cohort training, no company equipment, a cross-city move, relocation support requested, and normally remote work**, include exactly these sections:

- `a`: `position`, `start_date`
- `b`: `contact_name`, `contact_email`
- `e`: `relocation_contact`, `relocation_deadline`
- `f`: `access_slot`

**Evidence:** In trajectory **R10** (work order **T07**), the first writes of `a`, `b`, `e`, and `f` were accepted and each earned reward 1. The submitted letter succeeded with exactly those four sections, so every other catalog section is excluded for this flag combination, even if the reference supplies values for it. Submission’s reward 0 is normal; `task_success: true` confirms completeness.

**Limits:** This is the only tested flag combination. For each included section, “never required” is ruled out; for each omitted section, “always required” is ruled out. But `a` and `b` could be always required or conditional. For `e`, move alone, request alone, either, and both all fit. For `f`, remote-only and always-required both fit; on-site-only does not. An omitted section could be never required or triggered by a condition false here, such as cohort training or equipment issuance. Do not extend the observed section set to a different flag combination without more evidence.

**For future letters:** Evaluate each section separately. Copy the exact catalog field names and current work-order strings, not T07’s values. Verify before writing: an accepted write cannot be edited or removed, and a second copy cannot repair it. Check that the draft contains exactly one copy of each required section, and reserve one of the 12 calls for `submit`.
</trajectory_skill>

<trajectory_skill id="R11">
# Onboarding letters: provisional inclusion rules

**Verified condition.** When `cohort_training`, `company_equipment`, and `normally_remote` are true, and `cross_city_move` and `support_requested` are false, include exactly these sections:

- `a`: `position`, `start_date`
- `b`: `contact_name`, `contact_email`
- `c`: `training_session`, `training_date`
- `d`: `handover_method`, `handover_date`
- `f`: `access_slot`

In **R11 (T25)**, writes 1–5 each earned reward 1, confirming inclusion and correct field values. The submission at step 6 had `task_success: true`, so every other catalog section was unnecessary for this profile. Submission’s reward 0 is normal; the omissions are established by the successful final letter, not by step rewards.

**What remains untested.** R11 rules out *never required* for `a`, `b`, `c`, `d`, and `f`, and *always required* for the omitted sections. It does not establish that `a` or `b` is unconditional, or that `c`, `d`, and `f` depend solely on training, equipment, and remote work, respectively. For example, both “`f` when normally remote” and “`f` when normally remote and issued equipment” fit; “`f` only when on site” does not. A relocation section could be never required, or triggered by a move, a support request, or both; R11 had neither flag. No different flag profile is settled by this record alone.

**Execution.** Evaluate each section separately. Copy only its catalog fields from the current work order, not from T25. Verify values before appending: a rejected call leaves the draft unchanged, but an accepted wrong copy cannot be repaired by adding another. Write each required section once and reserve one call to submit.
</trajectory_skill>

<trajectory_skill id="R12">
# Provisional skill: Select onboarding-letter sections

**Confirmed case — R12 / T30.** When `cohort_training`, `company_equipment`, `cross_city_move`, and `support_requested` are all true and `normally_remote` is false, write exactly these sections:

- `a`: `position`, `start_date`
- `b`: `contact_name`, `contact_email`
- `c`: `training_session`, `training_date`
- `d`: `handover_method`, `handover_date`
- `e`: `relocation_contact`, `relocation_deadline`

R12’s five writes each earned reward `1`, confirming inclusion and correct field values. The submitted draft had `task_success: true`, confirming that **every other catalog section was unnecessary for this flag pattern**. The reference sheet supplies values even for unused sections; an available value is not evidence for inclusion.

**Other flag patterns are untested.** Evaluate each section separately and retain all rules consistent with the observations and the two-attribute limit. R12 rules out “never required” for `a`–`e` and “always required” for omitted sections, but not the reverse. For example, `c` could depend on training alone or on both training and equipment; `d` could depend on equipment alone or on both equipment and training. For `e`, requiring both a move and a support request, either one, or just one specific flag all fit. An omitted section could be never required or required only for remote employees. Do not treat any of these possibilities as established.

**Before writing**, check the selected IDs and copy exactly the catalog fields and string values from the current work order. Writes append and cannot be repaired by adding another copy. Reserve one call to submit. In historical records, a failed submission does not invalidate rewarded writes, and a zero-reward write alone does not establish exclusion.
</trajectory_skill>

<trajectory_skill id="R13">
# Onboarding letter: provisional inclusion skill

For the flag pattern in **R13 / T28**—cohort training, company equipment, and a cross-city move are **true**; support requested and normally remote are **false**—include exactly these sections:

- `a`: `position`, `start_date`
- `b`: `contact_name`, `contact_email`
- `c`: `training_session`, `training_date`
- `d`: `handover_method`, `handover_date`

R13’s first four writes each returned `ok: true` and `reward: 1`. The submission returned `status: submitted` and `task_success: true`; its final draft contained only `a`–`d`. That success establishes that **every other section was unnecessary for this pattern**, even though the reference supplied values for it. The submission’s `reward: 0` is expected and does not indicate failure.

**Do not generalize beyond the observed flags.** For `a`–`d`, “never required” is ruled out, but “always required” and conditional rules still fit. For example, `c` could depend on training alone or on training and equipment together; `d` could depend on equipment alone or on both. For omitted sections, “always required” is ruled out, but “never required” and conditions false in T28 still fit. In particular, a cross-city move alone did not trigger a relocation section; a rule requiring both a move and a support request remains possible. Evaluate each section separately: this record does not settle inclusion for any different flag pattern.

For a matching work order, copy the **current** reference strings into the exact catalog fields. Check the planned draft before writing: append each required section once, omit all others, and reserve one of the 12 calls for submission. An appended mistake cannot be edited or removed.
</trajectory_skill>

<trajectory_skill id="R14">
# Onboarding letters: use the verified profile, not a guessed policy

**Verified profile — R14 (work order T18):** Cohort training and relocation support requested were true; company equipment, cross-city move, and normally remote were false. Include exactly:
- `a`: `position`, `start_date`
- `b`: `contact_name`, `contact_email`
- `c`: `training_session`, `training_date`

R14’s three writes each earned reward `1`, and the submission succeeded with exactly `a`, `b`, and `c` in the final draft. This confirms that every other catalog section was unnecessary **for this profile**, even though the reference supplied values for them. The submit step’s reward `0` is normal and does not indicate failure.

**For other profiles, keep alternatives open.** R14 does not establish that `a` or `b` is always required, or that `c` follows cohort training alone rather than being always required or depending on a second flag. For the omitted relocation section, a support request alone is ruled out as a sufficient trigger: support was requested and the section was still absent from the successful draft. A cross-city move alone, a move combined with a support request, and never including the section are all consistent with R14. Evaluate each section separately against any further evidence.

**Before writing:** Decide the section set, then copy exactly the catalog fields and the current work order’s strings. Write each required section once, verify the draft, and reserve a call to submit. A rejected write leaves the draft unchanged; an accepted write cannot be edited or removed, and a second copy does not fix it.
</trajectory_skill>

<trajectory_skill id="R15">
## Onboarding letters: reuse the verified flag pattern

For work orders with **cohort training, no company equipment, a cross-city move, no relocation-support request, and normally on-site work**, write exactly one copy of `a` (`position`, `start_date`), `b` (`contact_name`, `contact_email`), and `c` (`training_session`, `training_date`). Copy the strings from the **current** work order. In **R15 / T20**, writes 1–3 each earned reward 1, and submission succeeded with exactly `a`, `b`, and `c`. That successful final draft—not the absence of step rewards for unwritten sections—establishes that every other catalog section was unnecessary for this flag pattern.

**For other flag patterns, keep the policy provisional.** For each of `a`, `b`, and `c`, “never required” is ruled out, but “always required,” a cohort-training trigger, a cross-city-move trigger, and compatible two-flag rules remain possible. For every omitted section, “always required” is ruled out, but “never required” and compatible conditional rules remain possible. In particular, R15 rules out a cross-city move **alone** being sufficient for relocation inclusion; it does not distinguish “support requested” from “move and support requested,” since support was not requested. Reference values for omitted sections are not evidence of inclusion.

Before writing, check each section’s exact catalog fields and current values. Writes are append-only; an accepted write does not prove correctness, and a second copy cannot repair a wrong first copy. Reserve one call for `submit`.
</trajectory_skill>

<trajectory_skill id="R16">
# Provisional skill: Onboarding letters

For the flag profile recorded in **R16/T11** (no cohort training, company equipment, no cross-city move, relocation support requested, normally remote), include `a`, `b`, and `d`. Their first writes each earned `reward: 1` (R16 steps 1–3), confirming that the sections and their values were correct. This rules out any policy that excludes them for this profile, but does not establish that they are always required. For example, an equipment-only rule for `d` and an equipment-and-remote rule both fit.

**Do not treat the zero reward for `f` as an exclusion.** R16 step 4 appended `access_slot: "2028-07-17 14:00 UTC"`, but T11 specified `"2027-08-09 09:30 UTC"`. The write was accepted, not validated for correctness. The letter failed after submission (step 5): `f` could have been required with the correct value, or it could have been an extra. Both explain the failure, and unwritten sections may also have been missing. R16 establishes no section exclusion for this profile.

For future letters, decide inclusion separately for each catalog section. Copy exactly the listed fields from the **current** work order, and verify each value before writing: an accepted wrong copy cannot be repaired by appending another. Write each required section once and reserve one call to submit.
</trajectory_skill>

<trajectory_skill id="R17">
# Onboarding letters: provisional inclusion rules

**Use the exact section set `{a, b, d}` when the five flags match R17/T12:** no cohort training, company equipment issued, cross-city move, no relocation support requested, and normally on site. R17’s first writes for `a` (`position`, `start_date`), `b` (`contact_name`, `contact_email`), and `d` (`handover_method`, `handover_date`) each earned reward 1. The submitted draft contained only those three and had `task_success: true`, establishing that every other catalog section was excluded for this flag combination. The unwritten sections had no individual step labels; submission’s reward 0 was expected.

**For other flag combinations, keep the policy provisional.** R17 rules out “never required” for `a`, `b`, and `d`, and “always required” for every omitted section. It does not distinguish always-required `a` or `b` from conditional rules that include them here. For `d`, “equipment issued” and “equipment issued AND cross-city move” both fit; equipment issued without a move is untested. For a relocation section, “cross-city move alone” is ruled out because the employee moved and the section was absent, but “support requested,” “move AND support requested,” and “never required” all remain possible. Evaluate each section separately and retain rules using at most two flags that fit the evidence.

**Before submitting**, copy the current work order’s exact strings into each selected section’s catalog fields. Reference values alone do not establish inclusion. Verify one copy of each required section and no extras before writing; there is no edit or remove action. Reserve one call for `submit`.
</trajectory_skill>

<trajectory_skill id="R18">
# Provisional skill: Assemble onboarding letters

Decide inclusion separately for each catalog section. A section can be always required, never required, or governed by at most two flags. The reference supplies values even for sections that do not apply, so a populated field is not evidence for inclusion.

**What R18 establishes.** For T15, `cohort_training=false` and `company_equipment=cross_city_move=support_requested=normally_remote=true`:

- **Include `a`, `b`, `d`, `e`, and `f`.** Their first writes matched the reference and each earned reward `1` (steps 1–5).
- **Exclude `x`.** Its first write was accepted and used the exact reference `referral_code`, but earned reward `0` (step 6). That rules out `x` for these flags and rules out an always-required policy. It does not distinguish never-required from a condition that is false here.
- **Leave unwritten sections unresolved**, including any catalog sections for training or the benefit. R18 gives them no step label. The extra `x` is enough to explain the failed submission (step 7); the failure does not establish whether anything was omitted.

**For other flag combinations, keep alternatives open.** The rewarded sections cannot be never-required, but one positive row does not establish that any is always required. Equipment-only for `d` and remote-only for `f` are plausible, not proven. For `e`, move-only, request-only, AND, and OR all fit because both relocation flags were true. Other allowed predicates that agree with this row remain possible.

**Before writing**, check each selected ID and its exact catalog fields against the current work order. Copy the current strings, not T15’s. Append each selected section once: an accepted wrong copy cannot be repaired by appending another, and a rejected call consumes a call without changing the draft. Live rewards are hidden. Reserve one of the 12 calls for `submit`.
</trajectory_skill>

<trajectory_skill id="R19">
## Onboarding letters: provisional skill from R19

For T29’s recorded conditions—cohort training, company equipment, cross-city move, and normally remote all **true**, relocation support requested **false**—include one copy each of `a`, `b`, `c`, `d`, and `f`. R19 steps 1–5 were accepted first writes with exact reference values and `reward: 1`, establishing that each section was required under those conditions.

**Exclude duplicates, not untested sections.** R19 step 6 accepted an exact duplicate of `a` but gave `reward: 0`. The submitted letter failed; the duplicate is a confirmed defect, but removing it alone is not known to yield a complete letter. No other section was written, so R19 establishes neither inclusion nor exclusion for those sections. Reference values alone do not establish applicability.

**Keep policy alternatives open.** For each confirmed section, `never required` and any rule that excludes T29’s flag combination are ruled out. `Always required` and conditional rules that include that combination remain possible. For example, `c` could depend on cohort training alone or on both cohort training and company equipment; R19 cannot distinguish them. Evaluate each section separately using at most two flags, and do not extrapolate to different flag combinations without evidence.

Before writing, check section applicability separately from field values. Copy exactly the catalog fields and current reference strings, write each required section once, and reserve one call to submit. An accepted write is not proof of correctness, and an appended mistake cannot be repaired by adding another copy.
</trajectory_skill>

<trajectory_skill id="R20">
# Provisional skill: Build onboarding letters from verified section evidence

**Include `a`, `b`, `c`, and `d` for the recorded profile.** In R20 (work order T27), cohort training, company equipment, relocation support requested, and normally remote were true; cross-city move was false. The first writes of `a` (position/start date), `b` (contact), `c` (training), and `d` (equipment handover) each earned reward `1`. The failed submission does not undo those observations. They rule out any policy that excludes one of those sections on that profile, including “never required.” They do not establish “always required.” Training and equipment are plausible triggers for `c` and `d`, respectively, but other rules using at most two attributes still fit.

**Do not treat a wrong-value write as evidence for exclusion.** R20’s first write of `f` was accepted but earned `0`: it used `2028-07-17 14:00 UTC` instead of the reference value `2027-11-29 11:00 UTC`. That rules out the submitted value as correct, not `f` as required. The draft could have failed because `f` was required but wrong, or because `f` was extra. Unwritten sections have no step labels, so omissions remain possible; reference values alone do not establish inclusion.

For future work orders, evaluate each section separately and retain any policy alternatives consistent with the evidence. Copy the current reference strings into exactly the catalog fields, verify them before the irreversible write, append each required section once, and reserve one call to submit.
</trajectory_skill>