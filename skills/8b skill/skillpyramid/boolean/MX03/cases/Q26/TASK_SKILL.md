# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and urgency signals using ordered condition evaluation.

## Possible Strategies
1. Identify the six facts (a-f) from the email content
2. Evaluate conditions in sequence: 
   - Condition 1: (a AND b) OR c → P0
   - Condition 2: d → P1
   - Condition 3: e AND f → P2
3. Default to P3 if all conditions are false

## Retrieved Lessons
- **Condition-priority mapping** follows strict evaluation order (a-b-c > d > e-f)
- **Workaround availability (c)** is a critical condition but requires pairing with urgent request (f) for P2
- **Executive sender (e)** alone does not elevate priority without explicit urgent request (f)
- **Deadline (d)** overrides other conditions when true

## Execution Checklist
1. **Identify facts**:
   - a: Service failure? (Email says "internal processing service is running normally" → false)
   - b: Customer business affected? (Customer work is unaffected → false)
   - c: No workaround? (Workaround is available → false)
   - d: Deadline stated? (No agreed delivery date → false)
   - e: Sender is executive? (Project Specialist → false)
   - f: Urgent request? ("This is urgent. Please act immediately" → true)

2. **Evaluate conditions**:
   - Condition 1: (a AND b) OR c → (false AND false) OR false → false
   - Condition 2: d → false
   - Condition 3: e AND f → false AND true → false

3. **Apply default**: All conditions false → **P3**

## Cautions
- Ensure accurate identification of all six facts
- Prioritize conditions in exact evaluation order (Condition 1 > Condition 2 > Condition 3)
- Verify that urgent requests (f) are explicitly stated, not implied
- Avoid assuming deadlines (d) or executive status (e) when not explicitly mentioned

Current observations and environment feedback always override this skill.