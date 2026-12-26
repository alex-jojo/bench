# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating conditions in strict priority order: service failure, business impact/deadline, and executive/urgent request.

## Possible Strategies
Evaluate conditions in sequence:
1. Check for service failure (a) → P0
2. Check for (business impact + no workaround) or deadline (d) → P1
3. Check for executive sender + urgent request (e AND f) → P2
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **condition-based-email-priority-assignment**: Confirms strict condition evaluation order and P0-P3 mapping.
- **hierarchical-email-priority-rule-system**: Validates that deadlines (d) alone trigger P1, and executive/urgent (e AND f) triggers P2.
- **MX-mx07-h13**: Demonstrates that d AND f together can override lower conditions, but only when a is false.

## Execution Checklist
1. **Identify service failure status** (a): Check if email reports service failure.
2. **Check business impact and workaround** (b AND c): Confirm customer work is blocked and no workaround exists.
3. **Verify deadline existence** (d): Look for stated deadlines in the email.
4. **Confirm sender urgency** (e AND f): Validate if sender is executive and explicitly requests urgent action.
5. **Apply condition hierarchy**:
   - If a is true → P0
   - Else if (b AND c) or d is true → P1
   - Else if (e AND f) is true → P2
   - Else → P3

## Cautions
- **Strict condition order**: Higher-priority conditions must be evaluated before lower ones.
- **Deadline parsing**: Ensure date/time formats (e.g., "09:00 on November 10") are correctly identified as d.
- **Sender role verification**: Confirm "executive" status from email metadata, not just content.
- **Urgent request detection**: Look for explicit phrases like "urgent," "immediate action," or "act now" to confirm f.

Current observations and environment feedback always override this skill.