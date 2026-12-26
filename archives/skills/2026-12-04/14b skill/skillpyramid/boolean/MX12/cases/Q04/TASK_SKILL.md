# mx-email-priority-evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Email triage based on service status, deadlines, sender role, and urgency requests through structured condition evaluation.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f) to determine priority. If none apply, use the default priority.

## Retrieved Lessons
- **mx-email-priority-framework**: Provides hierarchical evaluation framework for P0-P3 based on sequential condition checks.
- **MX-mx12-h06**: Defines urgency factors like service failure, customer impact, and executive sender.
- **mx-email-priority-hierarchy**: Maps conditions to priority levels with strict evaluation order (P0 > P1 > P2 > P3).

## Execution Checklist
1. **Check Condition 1**: If the email reports a service failure (a), the customer's business is affected (b), and the sender explicitly asks for urgent action (f), assign **P0** immediately.
2. **Check Condition 2**: If the sender is an executive (e) and explicitly requests urgent action (f), assign **P1**.
3. **Check Condition 3**: If the email states a deadline for completing the work (d), assign **P2**.
4. **Default to P3**: If none of the above conditions are met, assign **P3**.

## Cautions
- Ensure all six facts (a-f) are used exactly once across the three conditions.
- Verify condition evaluation order: P0 conditions override P1, which overrides P2, which overrides P3.
- A workaround (¬c) reduces urgency, even with business impact (b) or urgency requests (f).
- Deadlines (d) alone do not trigger P1 unless paired with an executive sender (e).

Current observations and environment feedback always override this skill.