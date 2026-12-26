# Email Priority Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured hierarchy of conditions: service failure, business impact/deadline, and executive/urgent request.

## Possible Strategies
Evaluate three ordered conditions in sequence:
1. **P0 Condition**: Service failure (a) alone triggers P0
2. **P1 Condition**: Business impact with workaround (b AND NOT c) OR deadline (d)
3. **P2 Condition**: Executive sender (e) with urgent request (f)
4. **Default**: P3 if no conditions apply

## Retrieved Lessons
- **condition-based-email-priority-assignment**: Confirms P0 is triggered by service failure (a) alone, regardless of other factors
- **hierarchical-email-priority-rule-system**: Establishes strict evaluation order where higher conditions override lower ones
- **MX-mx07-h09**: Highlights that executive sender (e) and urgency (f) only matter when lower conditions fail

## Execution Checklist
1. **Check for P0 Condition**:
   - Verify if the email reports a service failure (a = true)
   - If true, assign P0 and stop further evaluation

2. **Check for P1 Condition**:
   - If P0 not met, check if (b = true AND c = false) OR d = true
   - If true, assign P1 and stop further evaluation

3. **Check for P2 Condition**:
   - If P0/P1 not met, check if e = true AND f = true
   - If true, assign P2 and stop further evaluation

4. **Default to P3**:
   - If none of the above conditions are met, assign P3

## Cautions
- Strictly follow condition evaluation order; do not skip or reorder conditions
- Ensure each of the six facts (a-f) is used exactly once across conditions
- Do not assume missing facts (e.g., if deadline is not stated, d = false)
- P0 takes precedence over all other conditions, even if other urgency indicators (e,f) are present

Current observations and environment feedback always override this skill.