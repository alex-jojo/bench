# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict hierarchical order: 
1. Check for P0 (service failure + business impact + no workaround)
2. Check for P1 (business impact OR no workaround OR deadline)
3. Check for P2 (executive sender OR urgent request)
4. Default to P3 if no conditions are met

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Structured condition evaluation with service failure, business impact, and sender urgency as priority determinants. Higher conditions (P0/P1) override lower ones (P2/P3).
- **email-priority-determination**: Hierarchical evaluation of service failure, deadlines, and sender urgency. Conditions must be evaluated in exact sequence.
- **MX-mx04-h09**: When service failure blocks the customer but a workaround exists, prioritize as P1.
- **MX-mx04-h17**: A service failure with deadline but no business impact or urgency request defaults to P3.

## Execution Checklist
1. **Check for P0**: Confirm if service failure (a) + business impact (b) + no workaround (c) are all true.
2. **Check for P1**: If P0 is false, check if business impact (b) OR no workaround (c) OR deadline (d) is true.
3. **Check for P2**: If P0 and P1 are false, check if sender is executive (e) OR urgent request (f) is true.
4. **Default to P3**: If none of the above conditions are met.

## Cautions
- Always evaluate conditions in strict hierarchical order (P0 > P1 > P2 > P3).
- Higher priority conditions (P0/P1) override lower ones (P2/P3).
- Default to P3 only when no conditions (a-f) are met.
- The presence of a deadline (d) alone does not guarantee higher priority without business impact (b) or urgency (f).

Current observations and environment feedback always override this skill.