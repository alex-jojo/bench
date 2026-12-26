---
name: infer-ordered-triage-policy
description: |
  Combine profile-level feedback to infer an ordered email-triage policy and test where compatible policies disagree.
---

# Infer an Ordered Triage Policy

## Purpose
Use confirmed priorities and rejected submissions together to narrow the possible first-match policies without treating any single email as a general rule.

## When to Use
Use when historical emails were evaluated under the same policy and the feedback identifies whether each submitted priority was correct, but the policy itself is unknown or incomplete.

## Inputs / Expected Context
- Complete emails and their independent feedback records, each with a submitted label and a correct or incorrect result.
- Six Boolean facts: `a` = service failure; `b` = customer business impact; `c` = no workaround; `d` = stated completion deadline; `e` = executive sender; `f` = explicit request for urgent or immediate action.
- Three ordered conditions and a default, each mapped to a different label from `P0`, `P1`, `P2`, and `P3`.

## Workflow
1. **Encode each email as a complete six-fact profile.** Any stated completion deadline counts, however near or far. A request to follow the usual schedule makes explicit urgency false, even when work is blocked or a deadline is near. Assess service failure, business impact, and workaround availability separately.

2. **Compose the lower-level skills as sources of profile constraints.** Use each child for its exact profile. Correct feedback fixes that profile’s label; incorrect feedback excludes only the submitted label.

   Confirmed-label observations:
   - [reuse skill: MX-mx01-h01 | when: the executive-only profile matches | provides: confirmed label and trigger-versus-default check]
   - [reuse skill: MX-mx01-h03 | when: blocked work has a deadline and an urgent request | provides: confirmed label for the exact profile]
   - [reuse skill: MX-mx01-h05 | when: an executive sets a deadline, has no workaround, and requests routine handling | provides: confirmed label for the exact profile]
   - [reuse skill: MX-mx01-h07 | when: a blocking outage has no workaround and a routine deadline request | provides: confirmed label and non-default bound]
   - [reuse skill: MX-mx01-h09 | when: a non-executive urgently reports blocked work without a workaround or deadline | provides: confirmed label for the exact profile]
   - [reuse skill: MX-mx01-h11 | when: an executive urgently reports an outage with a workaround and a deadline | provides: confirmed label and non-default bound]
   - [reuse skill: MX-mx01-h13 | when: a deadline is the only false fact | provides: confirmed label, rule-position bound, and deadline comparison]
   - [reuse skill: MX-mx01-h15 | when: an executive urgently gives a deadline and has no workaround despite normal service and unaffected work | provides: confirmed label and non-default bound]
   - [reuse skill: MX-mx01-h17 | when: an executive urgently reports blocked work without an outage, workaround, or deadline | provides: confirmed label and non-default bound]
   - [reuse skill: MX-mx01-h19 | when: no workaround and a deadline are the only true facts | provides: confirmed label for the exact profile]

   Excluded-label observations:
   - [reuse skill: MX-mx01-h02 | when: failure and business impact are the only true facts | provides: exact-profile exclusion and a precedence check]
   - [reuse skill: MX-mx01-h04 | when: the deadline is the only true fact | provides: exact-profile exclusion]
   - [reuse skill: MX-mx01-h06 | when: no workaround, a deadline, and urgency are the only true facts | provides: exact-profile exclusion for candidate filtering]
   - [reuse skill: MX-mx01-h08 | when: an executive reports a blocking outage with a workaround and requests routine handling without a deadline | provides: exact-profile exclusion]
   - [reuse skill: MX-mx01-h10 | when: a deadline and urgency are the only true facts | provides: exact-profile exclusion]
   - [reuse skill: MX-mx01-h12 | when: an executive reports blocked work without an outage or workaround and requests routine handling by a deadline | provides: exact-profile exclusion and non-default bound]
   - [reuse skill: MX-mx01-h14 | when: a non-executive reports a blocking outage with a workaround and requests routine handling by a deadline | provides: exact-profile exclusion]
   - [reuse skill: MX-mx01-h16 | when: lack of a workaround is the only true fact | provides: exact-profile exclusion]
   - [reuse skill: MX-mx01-h18 | when: failure, business impact, and lack of a workaround are the only true facts | provides: exact-profile exclusion]
   - [reuse skill: MX-mx01-h20 | when: lack of a workaround and urgency are the only true facts | provides: exact-profile exclusion]

3. **Filter complete candidate policies.** Use each fact exactly once across the three conditions. Each condition may be one positive fact, two or three facts joined by AND or by OR, or `(X AND Y) OR Z`. Evaluate conditions in order and take the first true label; use the default only if all three are false. Keep candidates that satisfy every confirmation and avoid every excluded label. A rejected label could belong to a false condition, a true condition preempted by an earlier match, or an unreached default.

4. **Use false facts to bound the winning position.** A false condition must contain a false fact, and disjoint conditions cannot share one. With fewer than three false facts, the default is impossible. With only one false fact, the winner must be first or second. These bounds do not, by themselves, identify the winning expression.

5. **Compare profiles that differ in exactly one fact.** Check the existing records first, then identify an unobserved comparison only if needed. Prefer comparisons on which surviving candidates predict different labels. For example, when a missing deadline is the only false fact, adding it distinguishes a first-position winner from a second-position winner reached because a deadline-dependent first condition failed. Use rejected submissions only as exclusions when comparing records; predicted outcomes are not new evidence.

## Verification
Replay every historical profile against each retained candidate. Check fact encoding, disjoint fact use, distinct labels, and first-match order. A new profile’s priority is determined if all retained candidates agree, even if the full policy is unresolved. If no candidate survives, recheck the encoding and feedback rather than dropping an inconvenient record.

## Constraints / Guardrails
Do not carry a confirmation or exclusion over to a changed profile without support from the surviving policies. An unchanged label does not prove that the changed fact never matters. Do not assume that conditions appear in priority-label order or that a matching condition wins when an earlier one is true.

## Output
A policy if uniquely determined, or the remaining policy alternatives. For a target email, provide the agreed priority when determined; otherwise identify the remaining labels and, if useful, a one-fact comparison that would distinguish them.
