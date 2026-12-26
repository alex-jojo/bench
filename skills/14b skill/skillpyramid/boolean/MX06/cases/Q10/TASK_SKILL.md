# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for service-related emails based on a structured evaluation of conditions in sequence.

## Possible Strategies
1. Check if service failure blocks customer work with no workaround (a AND b → P0).
2. Check if executive explicitly requests urgent action (e AND f → P2).
3. Check if deadline is stated or urgent request exists (d OR f → P2).
4. Default to P3 if none apply.

## Retrieved Lessons
- **hierarchical-priority-evaluation-framework**: Conditions must be evaluated in strict sequence. Executive sender (e) and urgency (f) modify but do not override the primary hierarchy.
- **MX-mx06-h15**: When customer's business is affected (b) and no workaround is available (c), prioritize P1. However, this does not apply here as c is false.
- **priority-assignment-framework**: Executive sender (e) and urgency (f) influence condition interpretation but do not override the primary condition hierarchy.

## Execution Checklist
1. **Identify facts**:
   - a: Service failure? (False)
   - b: Customer business affected? (True)
   - c: No workaround available? (False)
   - d: Deadline stated? (False)
   - e: Sender is executive? (True)
   - f: Urgent request? (True)

2. **Evaluate conditions in order**:
   - **Condition 1 (a AND b)**: False (a is false)
   - **Condition 2 (b AND c)**: False (c is false)
   - **Condition 3 (d OR f)**: True (f is true)

3. **Assign priority**:
   - First true condition is Condition 3 → Assign **P2**.

## Cautions
- Requires precise identification of service status, workaround availability, and explicit urgency markers in email text.
- Executive sender (e) and urgency (f) do not override the primary condition hierarchy.
- Default to P3 only when no conditions are met.

Current observations and environment feedback always override this skill.