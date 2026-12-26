<trajectory_skill id="H01">
## Provisional skill: Executive-only email

Use **P0** when the sender is an executive and none of the other priority facts is present. **H01** confirms this exact pattern, including the request to follow the usual schedule.

Two explanations remain: the executive fact alone triggered a P0 condition, or it needed another fact to trigger its condition and P0 was the default. A condition that omits the executive fact could not have triggered in H01. Do not assume executive status is always sufficient or necessary for P0.

To distinguish the explanations, test the same pattern with a nonexecutive sender. If it still yields P0, P0 is the default; if it does not, the executive fact alone triggered the P0 condition in H01.
</trajectory_skill>

<trajectory_skill id="H02">
## Provisional skill: Failure with a workaround

In **H02**, the service failed and the customer’s work was blocked, but a workaround was available. There was no deadline, and the non-executive sender asked for routine follow-up. **P0 is ruled out for this exact profile; P1, P2, and P3 remain possible.**

A P0 rule triggered by failure and business impact alone would have won here: it would use both true facts, leaving no earlier rule able to match. Other explanations remain open: the P0 condition may not have matched, an earlier rule may have taken precedence, or P0 may be a default that was bypassed. Don’t infer that a workaround always rules out P0 or that adding urgency, a deadline, executive involvement, or loss of the workaround would produce P0.
</trajectory_skill>

<trajectory_skill id="H03">
## Provisional skill: Match the H03 pattern

Assign **P0** when the facts match **H03**: the customer’s work is blocked, a deadline is stated, and the sender explicitly requests immediate action, even though the service is operating normally, a workaround exists, and the sender is not an executive.

H03 confirms P0 for that combination only. If P0 came from a matching condition, it did not require a service failure, the absence of a workaround, or an executive sender. An urgency-only condition, a condition requiring both business impact and a deadline, and a P0 default are all consistent with H03.

For a new case that differs from H03, don’t assume its priority carries over. Look for observations that vary urgency, deadline, or business impact one at a time to test which differences change the label.
</trajectory_skill>

<trajectory_skill id="H04">
## Triage deadline-only emails

In **H04**, the delivery deadline was the only true fact. The request to follow the usual schedule did not count as urgency. **Rule out P2 for this exact fact pattern**; P0, P1, and P3 remain possible.

The deadline may satisfy a condition on its own, or it may require another fact that was absent, leaving the default to apply. H04 does not distinguish these explanations. Don’t infer that deadlines always escalate or that P2 is ruled out when other facts change.
</trajectory_skill>

<trajectory_skill id="H05">
## Provisional priority skill

Use **P2** when the facts match **H05**: the service is running normally, the customer’s work is unaffected, no workaround is available, delivery has a stated deadline, and an executive sender asks for the usual schedule rather than urgent action. The deadline and the routine request coexist; don’t read the deadline as an urgency request. The confirmed result rules out P0, P1, and P3 for this exact combination.

For a case that differs, don’t assume P2 still applies. H05 does not establish whether P2 came from a rule based on executive status, the deadline, lack of a workaround, or a combination of facts. P2 could also be the default if no condition matched. Those explanations remain open.
</trajectory_skill>

<trajectory_skill id="H06">
## Provisional email-triage skill

Use **H06** as a calibration case: the service was operating normally, the customer’s business was unaffected, no workaround was available, a delivery deadline was stated, and a non-executive explicitly requested immediate action. **P1 is ruled out for this exact combination; P0, P2, and P3 remain possible.**

Reject any candidate policy that returns P1 for H06, but don’t infer which condition decided the result. The urgent request might have triggered a non-P1 outcome, another condition might have taken precedence, or no condition might have matched and the default applied. H06 does not establish what urgency, a deadline, or the lack of a workaround does on its own.
</trajectory_skill>

<trajectory_skill id="H07">
## Provisional priority skill

Use **P3** for the pattern confirmed in **H07**: a service failure blocks the customer’s work, no workaround exists, and a delivery deadline is stated, but the sender is not an executive and asks for the usual schedule. The deadline does not turn that request into an urgent one.

**P3 was not the default.** Only two facts were false, and each of the three rules would need a distinct false fact to fail. What remains unresolved is which rule matched: P3 could have matched first on service failure alone, or later on a combination of facts after earlier rules failed. H07 does not establish that service failure alone is enough, or that changing the sender or urgency would change the priority.
</trajectory_skill>

<trajectory_skill id="H08">
## Provisional skill: Use H08 to rule out P0 for the same fact pattern

**H08** ruled out **P0** for a service failure that blocked the customer’s work, with a verified workaround, no stated deadline, and a COO asking for follow-up on the usual schedule. The customer being blocked did not negate the workaround or make the request urgent.

For future emails with that same fact pattern, exclude P0; the correct priority is still unknown. For other patterns, keep several explanations open: the P0 condition may have been false, it may have been true but overridden by an earlier match, or P0 may be the default and an earlier condition matched. H08 does not establish that any one fact always triggers or prevents P0.
</trajectory_skill>

<trajectory_skill id="H09">
## Provisional priority skill

Use **P0** for the pattern confirmed by **H09**: the service is running normally, the customer’s work is blocked, no workaround or deadline exists, and a non-executive explicitly requests immediate action.

H09 rules out service failure, a deadline, or executive status as a prerequisite for P0 in this case. It does not identify what produced P0: explicit urgency could have triggered it, customer blockage plus no workaround could have triggered it, or P0 could have been the default. Urgency alone and the same blockage without an urgent request are both untested.
</trajectory_skill>

<trajectory_skill id="H10">
## Provisional priority skill

**H10:** A non-executive gave a firm deadline and explicitly requested immediate action. The service was working, the customer’s work was unaffected, and a workaround was available. For this exact combination, rule out **P2**; **P0, P1, and P3** remain possible.

Do not assume the deadline or urgency determines the priority. A rule could match either fact alone or require both; the default is also possible if neither fact satisfies its condition. Cases that remove only the deadline or only the urgent request are untested, so carry neither the P2 exclusion nor any priority assignment over to them.
</trajectory_skill>

<trajectory_skill id="H11">
# Provisional skill: Match H11’s priority pattern

Use **P1** for the pattern confirmed by **H11**: the service failed, the customer’s work was unaffected, a workaround was available, and an executive gave a deadline and explicitly requested immediate action.

P1 was a matched condition, not the default: only two facts were false, so they could not make all three disjoint conditions false. H11 rules out P0 for this exact pattern, but does not rule out P0 if the customer’s work is affected or the workaround disappears.

The winning condition and its position remain unknown. It could depend on the failure, deadline, executive status, immediate-action request, or a combination. Don’t generalize P1 to cases that share only some of those details.
</trajectory_skill>

<trajectory_skill id="H12">
## Provisional skill: Triage cases like H12

Do not assign **P1** when the facts match H12: the service is running normally, the customer’s work is blocked with no workaround, a delivery deadline is stated, and the COO asks for routine follow-up rather than immediate action. **P0, P2, and P3** remain possible; H12 does not establish which is correct.

At least one condition must match this profile: only two facts are false, so at least one of the three conditions contains only true facts. The default therefore cannot decide H12. The record does not reveal which condition wins—customer impact and lack of a workaround could be decisive, or the deadline or executive status could matter under a different ordering. Keep **P1** open for profiles that differ from H12.
</trajectory_skill>

<trajectory_skill id="H13">
## Priority triage skill — provisional

Use **P3** for the pattern confirmed in **H13**: an unresolved service failure blocks the customer’s work, no workaround is available, and an executive explicitly requests immediate action, but no completion deadline is stated.

In H13, P3 must come from the **first or second** condition. Only a condition that requires the deadline could be false, so the third condition and default are ruled out as explanations. Two possibilities remain: P3 is first, or P3 is second and a deadline-dependent first condition was skipped.

A case identical to H13 except for a stated deadline would distinguish them: it would stay P3 if P3 is first and take the first condition’s label otherwise. H13 does not establish which of its other facts are necessary or sufficient for P3.
</trajectory_skill>

<trajectory_skill id="H14">
## Provisional skill: Outage with a workaround and routine follow-up

**H14:** Rule out **P0** for the recorded combination: a service failure blocked the customer’s work, a workaround was available, a delivery deadline was stated, and a non-executive sender requested follow-up on the usual schedule. The deadline counts, but it does not make the request urgent.

**P1, P2, and P3 remain possible.** H14 does not show whether a P0 condition was false, an earlier condition took precedence, or P0 was an unreached default. Do not generalize this result to cases without a workaround, with an executive sender, or with an explicit request for urgent action.
</trajectory_skill>

<trajectory_skill id="H15">
## Provisional skill: Recognize the H15 profile

Assign **P2** when the service is running normally and the customer’s work is unaffected, but there is no workaround, a delivery deadline is stated, and an executive explicitly asks for immediate action. **H15** confirms P2 for this exact combination; neither service failure nor business impact is required for P2.

P2 is not the default: only two facts are false in H15, so they cannot make all three separate conditions false. The record does not establish where the P2 condition appears or what triggers it. A no-workaround trigger and a trigger requiring both executive status and explicit urgency are both consistent with H15. Do not generalize P2 to a changed profile on this evidence alone.
</trajectory_skill>

<trajectory_skill id="H16">
### Provisional skill: No workaround, otherwise routine

In **H16**, lack of a workaround was the only positive fact: the service was healthy, the customer’s work was unaffected, no deadline was stated, and a non-executive asked for the usual schedule. For that exact pattern, rule out **P2**; **P0, P1, and P3** remain possible.

The record does not show whether lack of a workaround triggers a condition on its own or needs another fact, in which case the default applies. Do not extend the P2 exclusion to other fact patterns.
</trajectory_skill>

<trajectory_skill id="H17">
## Provisional skill: Triage blocked work without a service failure

Use **P1** for the fact pattern confirmed by **H17**: the service is running normally, the customer’s work is blocked, there’s no workaround or deadline, and an executive explicitly asks for immediate action.

P1 was not the default: with only two facts false across three disjoint conditions, at least one condition had to be true. Neither a service failure nor a deadline is required for P1, though either could matter in other cases.

H17 does not isolate the trigger. An urgent request alone, executive status alone, or blocked work combined with no workaround could each explain P1 under a compatible policy. The rule order is also unresolved. Don’t assume P1 still applies when one of the recorded facts changes.
</trajectory_skill>

<trajectory_skill id="H18">
## Provisional priority skill

- **Rule out P2 for the full H18 pattern:** the service failed, the customer’s work is blocked, no workaround or completion deadline exists, and a non-executive sender requests follow-up on the usual schedule. The blockage does not turn that request into an urgent one. **H18** leaves P0, P1, and P3 possible.
- **Keep the policy unresolved.** A P2 condition could have been false or preempted by an earlier match; P2 could also be the default and have been bypassed. The record does not identify the winning condition or establish what happens when any of the facts change.
</trajectory_skill>

<trajectory_skill id="H19">
## Provisional priority skill

Use **P2** for the profile confirmed by **H19**: the service is operating normally, the customer’s work is unaffected, no workaround is available, a delivery deadline is stated, and a non-executive sender asks for the usual schedule. Do not treat the deadline or the request to acknowledge receipt as an escalation.

H19 rules out the other priorities for that exact profile, but it does not identify the rule. The deadline, the lack of a workaround, or their combination could have triggered P2; P2 could also have been the default. Cases with only one of those two facts are untested, so do not assume either fact is necessary or sufficient.
</trajectory_skill>

<trajectory_skill id="H20">
## Triage skill: Urgent requests without an outage

When an email explicitly asks for immediate action and says no workaround is available, but reports no service failure, business impact, or deadline and comes from a non-executive, rule out **P1** for that exact pattern (H20). **P0, P2, and P3** remain possible.

H20 does not show whether urgency alone, lack of a workaround alone, or both together trigger a condition. Neither may trigger one, leaving the default to apply. Treat cases that change either fact as untested rather than carrying over the P1 exclusion.
</trajectory_skill>