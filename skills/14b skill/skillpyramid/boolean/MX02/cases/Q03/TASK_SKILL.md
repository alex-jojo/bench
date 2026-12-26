# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating three ordered conditions composed of six distinct facts (a-f) in sequence.

## Possible Strategies
Evaluate conditions in strict order:
1. Check for highest urgency (P0) via service failure + business impact + no workaround, or deadline + urgent request
2. Check for medium urgency (P1) via deadline + no workaround, or executive sender + urgent request
3. Check for lower urgency (P1/P2) via deadline alone or executive sender alone
4. Default to P3 if no conditions are met

## Retrieved Lessons
- **mx-email-priority-evaluation-schema**: Structured condition evaluation for priority assignment
- **mx-priority-evaluation-logic**: Abstract logic for combining service failure, deadlines, and sender role
- **MX-mx02-h07**: Consider customer impact and workaround status in priority determination

## Execution Checklist
1. **Identify facts**:
   - a = Service failure (true)
   - b = Business impact (false)
   - c = No workaround (false)
   - d = Deadline specified (true)
   - e = Executive sender (true)
   - f = Urgent/immediate action requested (false)

2. **Evaluate conditions in order**:
   - **Condition 1**: 
     - (a AND b AND c) → false
     - (a AND b) → false
     - (d AND f) → false
     - (c AND d) → false
     - (e AND f) → false
   - **Condition 2**:
     - (e AND f) → false
     - (c AND d) → false
     - (f) → false
   - **Condition 3**:
     - (d) → true → **P1**
     - (e) → true → **P2** (but P1 takes precedence as it appears first)

3. **Assign priority**:
   - First true condition is (d) → **P1**

## Cautions
- Conditions must be evaluated in strict order (1 → 2 → 3)
- Deadline alone (d) only justifies P1 if no higher conditions apply
- Executive sender (e) alone does not trigger P0 without service failure or urgent request
- A deadline (d) and executive sender (e) together may justify P1 even without business impact

Current observations and environment feedback always override this skill.