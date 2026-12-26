# Email Priority Hierarchy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a strict hierarchical evaluation of explicit conditions involving service status, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if service failure + customer impact + no workaround (a AND b AND c) → P0
2. Check if customer impact + executive sender (b AND e) → P1
3. Check if workaround available + urgent request (c AND f) → P2
4. Check if deadline + executive sender (d AND e) → P1
5. Check if urgent request (f) → P0
6. Default to P3 if no conditions met

## Retrieved Lessons
- **email-priority-hierarchy-abstract-framework**: Conditions must be evaluated in strict sequence (a → b → c → d → e → f). Lower-priority conditions cannot override higher-priority conditions once a match is found.
- **email-priority-determination-via-condition-hierarchy**: Urgency requests (f) can trigger P0, but only after higher conditions are evaluated.
- **MX-mx12-h14**: (d AND e) alone does not trigger P0 without service failure (a). (b AND e) is sufficient for P1 even without a deadline.
- **MX-mx12-h04**: A deadline (d) alone may justify P2 if no higher conditions are met.

## Execution Checklist
1. **Identify facts**:
   - a = Service failure: ✅ (internal processing service has failed)
   - b = Customer business affected: ✅ (customer work is blocked)
   - c = No workaround available: ❌ (workaround is available)
   - d = Deadline stated: ✅ (delivery must be completed by 09:00 on November 10)
   - e = Executive sender: ✅ (Chief Operating Officer)
   - f = Urgent action requested: ✅ ("This is urgent. Please act immediately")

2. **Evaluate conditions in order**:
   - (a AND b AND c) → ❌ (c is false)
   - (b AND e) → ✅ → Assign **P1**
   - (c AND f) → ❌ (c is false)
   - (d AND e) → ✅ → Would assign P1, but evaluation stops at earlier match
   - f → ✅ → Would assign P0, but evaluation stops at earlier match

3. **Final Priority**: **P1**

## Cautions
- Strictly follow the evaluation order: a → b → c → d → e → f. Earlier matches override later conditions.
- Do not assume P0 from (d AND e) without service failure (a) or customer impact (b).
- Urgent request (f) can only trigger P0 if no higher conditions are met first.
- Workaround availability (c) interacts differently with deadlines and urgency requests.

Current observations and environment feedback always override this skill.