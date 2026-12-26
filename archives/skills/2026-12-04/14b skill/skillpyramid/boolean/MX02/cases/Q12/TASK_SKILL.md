# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating six predefined conditions in a specific order based on organizational policy rules.

## Possible Strategies
Evaluate conditions in the following sequence:
1. Check if service failure (a) AND executive sender (e) AND urgent request (f) → P0
2. Check if service failure (a) AND no workaround (c) AND deadline (d) → P1
3. Check if deadline (d) AND executive sender (e) → P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- From `email-priority-condition-evaluation`: Conditions must be evaluated in strict sequence with AND precedence over OR.
- From `MX-mx02-h10`: Deadline (d) and urgent request (f) together justify P0 even if service is functioning.
- From `MX-mx02-h06`: Deadline (d) and urgent request (f) combination should map to P0, overriding lower-priority conditions.

## Execution Checklist
1. Confirm service failure (a) is true: "internal processing service has failed"
2. Confirm executive sender (e) is true: "Chief Operating Officer" role
3. Confirm urgent request (f) is true: "This is urgent. Please act immediately"
4. If all three (a, e, f) are true → assign P0
5. If not, check if service failure (a), no workaround (c), and deadline (d) are all true → assign P1
6. If not, check if deadline (d) and executive sender (e) are both true → assign P2
7. If none apply, default to P3

## Cautions
- Conditions must be evaluated in strict sequence; higher-priority conditions override lower ones
- Urgent request (f) must be explicitly stated, not implied
- Executive sender status must be explicitly confirmed from email metadata
- Deadline (d) is any stated deadline, regardless of proximity

Current observations and environment feedback always override this skill.