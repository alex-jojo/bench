---
name: infer-policy-from-profile-feedback
description: |
  Combine exact-profile feedback with ordered-policy inference to classify a target email or identify what remains unresolved.
---

# Infer a Triage Policy from Profile Feedback

## Purpose
Use historical email feedback to constrain the current triage policy. Keep a confirmed label for one profile separate from an explanation of which rule produced it.

## When to Use
Use when independent feedback records come from the same unknown or partially known email-triage policy and you need to classify a target email or distinguish the remaining policy alternatives.

## Inputs / Expected Context
- Complete historical emails and their feedback records, each with a submitted priority and a correct or incorrect result. Include the complete target email if classification is requested.
- Six Boolean facts: `a` = service failure; `b` = customer business impact; `c` = no workaround; `d` = stated completion deadline; `e` = executive sender; `f` = explicit request for urgent or immediate action.
- Three ordered conditions and a default, mapped to four distinct labels from `P0` through `P3`. Each fact occurs exactly once across the conditions. Allowed expressions are a single positive fact, two or three facts joined by AND or by OR, or `(X AND Y) OR Z`.

## Workflow

### Encode the emails and gather exact-profile constraints
Encode all six facts for each historical email and the target. Assess service failure, business impact, and workaround availability separately. Any stated completion deadline counts, however near or far. A request to follow the usual schedule makes urgency false even when work is blocked or the deadline is near.

Correct feedback fixes the label for the complete profile. Incorrect feedback excludes only the submitted label for that profile; it does not confirm any alternative. Use these observation skills only for their exact profiles.

**Confirmed labels**
- [reuse skill: MX-mx01-h01 | when: only executive status is true | provides: confirmed label]
- [reuse skill: MX-mx01-h03 | when: only business impact, a deadline, and urgency are true | provides: confirmed label]
- [reuse skill: MX-mx01-h05 | when: only lack of a workaround, a deadline, and executive status are true | provides: confirmed label]
- [reuse skill: MX-mx01-h07 | when: only failure, business impact, lack of a workaround, and a deadline are true | provides: confirmed label]
- [reuse skill: MX-mx01-h09 | when: only business impact, lack of a workaround, and urgency are true | provides: confirmed label]
- [reuse skill: MX-mx01-h11 | when: only failure, a deadline, executive status, and urgency are true | provides: confirmed label]
- [reuse skill: MX-mx01-h13 | when: the deadline is the only false fact | provides: confirmed label]
- [reuse skill: MX-mx01-h15 | when: only lack of a workaround, a deadline, executive status, and urgency are true | provides: confirmed label]
- [reuse skill: MX-mx01-h17 | when: only business impact, lack of a workaround, executive status, and urgency are true | provides: confirmed label]
- [reuse skill: MX-mx01-h19 | when: only lack of a workaround and a deadline are true | provides: confirmed label]

**Excluded labels**
- [reuse skill: MX-mx01-h02 | when: only failure and business impact are true | provides: exact-profile exclusion]
- [reuse skill: MX-mx01-h04 | when: only the deadline is true | provides: exact-profile exclusion]
- [reuse skill: MX-mx01-h06 | when: only lack of a workaround, a deadline, and urgency are true | provides: exact-profile exclusion]
- [reuse skill: MX-mx01-h08 | when: only failure, business impact, and executive status are true | provides: exact-profile exclusion]
- [reuse skill: MX-mx01-h10 | when: only a deadline and urgency are true | provides: exact-profile exclusion]
- [reuse skill: MX-mx01-h12 | when: only business impact, lack of a workaround, a deadline, and executive status are true | provides: exact-profile exclusion]
- [reuse skill: MX-mx01-h14 | when: only failure, business impact, and a deadline are true | provides: exact-profile exclusion]
- [reuse skill: MX-mx01-h16 | when: only lack of a workaround is true | provides: exact-profile exclusion]
- [reuse skill: MX-mx01-h18 | when: only failure, business impact, and lack of a workaround are true | provides: exact-profile exclusion]
- [reuse skill: MX-mx01-h20 | when: only lack of a workaround and urgency are true | provides: exact-profile exclusion]

### Infer compatible policies
[reuse skill: infer-ordered-triage-policy | when: the exact-profile constraints are ready | provides: verified candidate filtering, rule-position bounds, and one-fact disagreement checks]

### Resolve the target
Report a target priority if all surviving policies predict the same label, even if the full policy remains unresolved. If they disagree, report the remaining target labels and, when useful, present a one-fact comparison identified by the inference skill that separates surviving alternatives. Prefer comparisons covered by existing records. Use rejected submissions only as exclusions, and label unobserved outcomes as predictions, not evidence.

## Verification
Confirm that the delegated inference verified each retained policy against every historical record. If no policy survives, recheck the fact encoding, feedback interpretation, and policy syntax rather than discarding a record. Do not report a target label as determined unless at least one policy survives and all survivors agree.

## Constraints / Guardrails
Do not turn an exact-profile result into a general trigger or carry it over to a changed profile without support from the surviving policies. An unchanged label in a one-fact comparison does not show that the changed fact never matters. Priority rank does not determine condition order.

## Output
For a target email, return the agreed priority or the remaining possible labels and, when useful, a one-fact comparison. If the task is to infer the policy itself, return the uniquely supported policy or the remaining alternatives.
