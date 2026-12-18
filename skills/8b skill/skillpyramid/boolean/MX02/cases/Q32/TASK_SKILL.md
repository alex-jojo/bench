# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by assessing service failure, business impact, deadlines, executive involvement, and urgency using ordered conditions to assign P0-P3 priorities.

## Possible Strategies
1. Check if the sender is an executive (e) and if there's an explicit deadline (d) - this combination triggers P0
2. If no deadline but urgent request (f) or no workaround (c) - evaluate for P1
3. If executive sender (e) or urgent request (f) without deadline - consider P2
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- Condition-priority-evaluation: Use ordered conditions (executive + urgency, deadline/business impact, service failure/no workaround) with strict evaluation order
- mx-email-deadline-priority: Deadlines (d) combined with executive sender (e) require immediate attention (P0)
- mx-email-priority: Urgent requests (f) and business impact (b) elevate priority even without deadlines

## Execution Checklist
- Check sender role (e): Executive? [Yes]
- Identify explicit deadline (d): "delivery must be completed by 09:00 on November 10" [Yes]
- Confirm business impact (b): "customer's work is blocked" [Yes]
- Check for workaround (c): "workaround is available" [No]
- Detect urgent request (f): "This is urgent. Please act immediately" [Yes]

## Cautions
- Conditions must be evaluated in strict order: (d AND e) → P0 takes precedence over (c OR f) → P1
- Executive sender (e) combined with deadline (d) always triggers P0
- Business impact (b) alone without deadline or executive involvement results in P1
- Default to P3 only if all conditions (a, b, c, d, e, f) are false

Current observations and environment feedback always override this skill.