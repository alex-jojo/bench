# Infer Onboarding Section Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine section eligibility separately from field accuracy, then prepare an onboarding letter with exactly one correct copy of each required section.

## Possible Strategies
Start with a verified successful episode for the same five-flag profile, if available. Its final draft gives the exact section set, but its field values apply only to that historical work order.

Otherwise, evaluate each catalog section independently. Consider always, never, and every Boolean truth table over one or two of the five flags. Discard rules that contradict reliable inclusion or exclusion evidence. If the remaining rules agree on the current profile, use that decision even if they differ on other profiles. If they disagree, seek stronger evidence; if none survive, recheck the flags and evidence labels.

## Retrieved Lessons
The verified OL01 records in `infer-and-draft-onboarding-sections` support this policy: `a` and `b` are always required; `c` requires cohort training; `d` requires company equipment; `e` requires both a cross-city move and a relocation support request; `f` requires normally remote work; `x` and `y` are never required. Apply these mappings only to the same company policy and check the section IDs and fields against the current catalog. For Q03, company equipment is the only true flag, so the supported section set is `a`, `b`, and `d`.

A successful historical draft labels included sections as required and omitted catalog sections as excluded. A rewarded write confirms inclusion. A zero-reward write confirms exclusion only if it was accepted, was the first appended copy of that section in its episode, and matched every catalog field and reference string. A failed outcome alone does not label any section. When comparing attempts for the same work order, check both section IDs and field values.

## Execution Checklist
1. Identify the current company, catalog, reference strings, and all five flags: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`.
2. Resolve inclusion for every catalog section before changing the draft. Do not treat the presence of a reference value as evidence of eligibility.
3. Prepare the entire plan: one entry per required section, exactly the catalog field names, and verbatim string values from the current work order. For Q03, verify `a` against `position` and `start_date`, `b` against `contact_name` and `contact_email`, and `d` against `handover_method` and `handover_date`.
4. Check that the draft is open and that `calls_left` covers the remaining entries plus one call reserved for submission. The episode permits 12 calls total. After any attempted append, compare `ok`, the full `draft`, `status`, and `calls_left` with the plan. A rejection consumes a call but leaves the draft unchanged; reconsider the arguments and budget before retrying.
5. Before submission, verify the complete draft by section ID and field value: no omissions, extras, or duplicates, and no altered strings. Section order does not matter. After submission, `status: submitted` confirms receipt, not the hidden grade. Use only actions exposed by the current environment.

## Cautions
Do not probe eligibility through live writes: rewards are hidden, and acceptance does not establish correctness. Accepted entries cannot be edited or removed, so a second copy cannot repair a wrong first copy. Unwritten sections in failed episodes carry no step label. Never copy historical field values into the current letter.

Current observations and environment feedback always override this skill.