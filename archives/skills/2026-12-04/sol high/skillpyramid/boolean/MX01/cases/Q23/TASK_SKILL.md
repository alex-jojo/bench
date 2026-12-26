# Infer Email Priority from Policy Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify one complete email as P0, P1, P2, or P3 under the current organization's policy. Separate what the email establishes from what the policy and feedback establish.

## Possible Strategies
- If the current policy is given, evaluate its conditions in order. Use the first matching label, or the default if none match.
- If the policy is hidden, check for confirmed feedback on the exact six-fact profile, then filter all legal policies against verified same-instance records. A target label can be determined even when the full policy cannot.
- If surviving policies disagree, use existing records to resolve the disagreement if possible. A profile differing in one fact can help identify what evidence would distinguish the policies, but a predicted outcome is not feedback.

## Retrieved Lessons
The ordered-policy and profile-feedback skills treat correct feedback as confirmation of the submitted label for that exact profile, and incorrect feedback as exclusion of only the submitted label. Neither result identifies the winning condition. A rejected label may belong to a false condition, a true condition preempted by an earlier match, or an unused default.

The supplied excerpts describe four exact-profile constraints. In the list below, all unlisted facts are false. Use these constraints only if the excerpts are established as records from the current instance:
- H17: b, c, e, f are true; P1 is confirmed. Work can be blocked without a service failure.
- H18: a, b, c are true; P2 is excluded. Blocked work does not turn a routine request into an urgent one.
- H06: c, d, f are true; P1 is excluded. Urgency, a deadline, and lack of a workaround do not establish a general rule.
- H02: a, b are true; P0 is excluded. A failed service can still have a workaround.

## Execution Checklist
1. **Encode the full email.** Read the body and sender role. Record each fact independently:
   - **a:** The email reports a service failure.
   - **b:** The customer's business is affected.
   - **c:** No workaround is available.
   - **d:** The email states a deadline for completing the work, however near or far.
   - **e:** The sender is an executive.
   - **f:** The sender explicitly asks for urgent or immediate action. A request to follow the usual schedule makes this false even if work is blocked or the deadline is near.
2. **Check the available evidence.** Look for the current policy and verified historical records. Match all six facts before applying exact-profile feedback. Keep each historical submission tied to its own observation.
3. **If the policy is hidden, enumerate legal candidates.** Partition the six facts into three ordered groups of one to three facts, using each fact exactly once. For each group, consider a single positive fact, an all-AND or all-OR expression of the appropriate size, and, for a three-fact group, each choice of the standalone fact in `(X AND Y) OR Z`. Assign the four labels bijectively to the three condition positions and the default. Retain only candidates that reproduce every confirmed label and avoid every excluded label.
4. **Verify the target prediction.** Evaluate each retained policy from the first condition to the last. If none survive, recheck the fact profiles, feedback semantics, and policy grammar rather than discarding an inconvenient record. If at least one survives and all predict the same label, the target is resolved. Otherwise, keep the set of possible labels.
5. **Use the allowed output.** When classification is required, provide one of P0, P1, P2, or P3. If the interface requires a single label despite unresolved evidence, use any supplied tie-break rule; otherwise choose among the surviving labels as a guess, not as a deduction.

## Cautions
- Label severity does not determine rule order. Do not infer P0 from urgent language, blocked work, or the number of true facts.
- A false condition must contain a false fact. Because the conditions are disjoint, a profile with only one false fact must match the first or second condition. This bounds the winning position, not its label.
- The supplied Project Specialist email has a, b, c, d, and f true and e false. The observation does not state the policy, and even if all four excerpted constraints are accepted, all four labels remain possible for this profile.
- Retrieval scores, titles, and references without outcomes are not feedback. Do not generalize a confirmed or rejected label to a changed profile without checking the compatible policies.

Current observations and environment feedback always override this skill.