# Email Priority Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency (P0-P3) using a strict hierarchical evaluation of explicit conditions involving service status, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Sequentially evaluate conditions in the following order:
1. Check if service failure + customer impact + no workaround exists (a AND b AND c)
2. Check if deadline exists and sender is executive (d AND e)
3. Check if explicit urgency request is made (f)
Assign priority based on the first true condition, defaulting to P3 if none apply.

## Retrieved Lessons
- **email-priority-determination-via-condition-hierarchy**: Hierarchical evaluation of service status, impact, and urgency factors. Conditions are evaluated in strict order: a → b → c → d → e → f.
- **MX-mx12-h04**: Deadline handling with specific date/time format recognition. A deadline (d) alone does not elevate priority unless combined with service failure (a) or customer impact (b).

## Execution Checklist
1. **Parse Email Content**: Identify explicit mentions of:
   - Service failure (a)
   - Customer business impact (b)
   - Workaround availability (c)
   - Deadline (d)
   - Executive sender (e)
   - Urgent action request (f)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: If (a AND b AND c) is true → Assign P0
   - **Condition 2**: If (b AND e) is true → Assign P1
   - **Condition 3**: If (c AND f) is true → Assign P2
   - **Condition 4**: If (d AND e) is true → Assign P1
   - **Condition 5**: If (f) is true → Assign P0

3. **Default Priority**: If none of the above conditions are met → Assign P3

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f).
- Overrides depend on explicit policy (e.g., f alone can trigger P0, but d AND e may not).
- Lower-priority conditions (e.g., deadlines or sender role) cannot override higher-priority conditions (e.g., service failure + impact) once a condition is matched.
- Avoid assuming P0 from (d AND e) without a service failure (a).

Current observations and environment feedback always override this skill.