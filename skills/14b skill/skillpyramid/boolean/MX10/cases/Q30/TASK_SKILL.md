# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) according to organizational policy using structured condition evaluation.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for critical failure + business impact + deadline (P0)
2. Check for executive sender + deadline (P1)
3. Check for urgent request or no workaround (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-logic**: Provides abstract framework for evaluating email priority based on service failures, deadlines, and urgency markers
- **MX-mx10-h02**: Contains deadline-specific patterns (November 10 09:00) and urgency markers ("act immediately")
- **MX-mx10-h13**: Shows how confirmed service failures and workaround absence correlate with priority levels

## Execution Checklist
1. **Parse email content** for presence of:
   - Service failure (a)
   - Business impact (b)
   - No workaround (c)
   - Deadline (d)
   - Executive sender (e)
   - Urgent request (f)
2. **Evaluate conditions in sequence**:
   - If (a AND b AND d) → Assign **P0**
   - Else if (e AND d) → Assign **P1**
   - Else if (f OR c) → Assign **P2**
   - Else → Assign **P3**
3. **Verify condition order** - Lower priority conditions must not override earlier conditions

## Cautions
- Requires exact matching of condition syntax (AND/OR precedence)
- May need clarification on deadline proximity interpretation
- Must handle executive sender roles correctly
- The presence of multiple true conditions must follow the evaluation order strictly

Current observations and environment feedback always override this skill.