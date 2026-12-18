# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by leveraging standardized condition-checking logic to assign P0-P3 based on service failure, business impact, deadlines, and urgency.

## Possible Strategies
1. Extract key facts from the email content.
2. Apply the standardized condition evaluation framework to determine priority.

## Retrieved Lessons
- **mx-email-priority**: Use condition-checking framework for service failure, business impact, deadlines, and urgency.
- **condition-priority-evaluation**: Apply ordered condition evaluation with priority mapping.

## Execution Checklist
1. **Check if email reports service failure (a)**: The email states the service is running normally → **False**.
2. **Check if customer's business is affected (b)**: The customer's work is blocked → **True**.
3. **Check for stated deadline (d)**: No deadline is mentioned → **False**.
4. **Check if sender is executive (e)**: Sender is Chief Operating Officer → **True**.
5. **Check for explicit urgent request (f)**: Email explicitly states "This is urgent" → **True**.

**Condition Evaluation**:
- **Condition 1**: (a AND b) OR (d AND e) → (False AND True) OR (False AND True) → False OR False → **False**.
- **Condition 2**: (c OR f) → (False OR True) → **True**. Assign **P1**.

## Cautions
- Ambiguous conditions may require re-evaluation. Ensure correct interpretation of "urgent" and "deadline" in context.
- The presence of an executive sender (e) and urgent request (f) does not override condition 2 if it is true.

Current observations and environment feedback always override this skill.