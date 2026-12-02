# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of conditions based on organizational policy.

## Possible Strategies
Evaluate email content against three ordered conditions (executive override > urgency + impact > deadline) and apply the first matching condition. Default to P3 if no conditions match.

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Provides the abstract schema for condition evaluation (executive override > urgency > critical failure > deadline > workaround > default).
- **MX-mx01-h03**: Confirms P0 when urgency (f), business impact (b), and deadline (d) are all present.
- **MX-mx01-h04**: Emphasizes that deadlines (d) alone are insufficient for P2 without urgency (f) or executive involvement (e).

## Execution Checklist
1. **Check for Executive Override (e)**:
   - If sender is an executive (e = true), assign **P0** immediately.
2. **Check for Urgency + Impact (f AND (b OR d))**:
   - If sender explicitly requests urgent action (f = true) and there is business impact (b = true) or a deadline (d = true), assign **P0**.
3. **Check for Deadline (d)**:
   - If deadline is specified (d = true) and no higher conditions apply, assign **P1**.
4. **Default**:
   - If none of the above apply, assign **P3**.

## Cautions
- Strictly follow the evaluation order: executive override > urgency + impact > deadline.
- Do not assume relationships between facts not explicitly stated in the email.
- Deadlines (d) alone are insufficient for P1 without urgency (f) or executive involvement (e).

Current observations and environment feedback always override this skill.