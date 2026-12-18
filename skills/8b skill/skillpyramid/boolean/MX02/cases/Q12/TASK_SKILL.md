# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by leveraging shared condition-checking logic to assign P0-P3 based on service failure, business impact, deadlines, and urgency.

## Possible Strategies
1. Extract key facts from the email content
2. Check if service failure (a) and business impact (b) are reported
3. Verify if a deadline (d) is explicitly stated and if sender is executive (e)
4. Confirm if no workaround (c) is available or urgent request (f) is made
5. Apply the first true condition from the shared evaluation logic

## Retrieved Lessons
- Uses standardized condition-checking framework from condition-priority-evaluation
- Prioritizes service failure (a) and deadline (d) as primary factors
- Recognizes executive sender (e) and urgent requests (f) as secondary factors
- Applies strict condition evaluation order: (a AND b) OR (d AND e) → P0, (c OR f) → P1, (e OR f) → P2, default P3

## Execution Checklist
- Check if service failure (a) is reported: "internal processing service has failed"
- Verify explicit deadline (d): "delivery must be completed by 09:00 on November 10"
- Confirm executive sender (e): "Chief Operating Officer"
- Check for urgent request (f): "This is urgent. Please act immediately"
- Apply condition 1: (d AND e) → P0 since deadline and executive sender are both true

## Cautions
- Conditions must be evaluated in strict order; executive status (e) only overrides if earlier conditions are false
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions
- Do not override business impact (b) or service failure (a) when applicable

Current observations and environment feedback always override this skill.