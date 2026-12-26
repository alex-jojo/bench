# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies standardized condition-evaluation logic to determine email priority levels (P0-P3) based on service failure, customer impact, and urgent request conditions.

## Possible Strategies
Evaluate conditions a-f in sequence using the standardized logic from condition-evaluation-logic. Check if (a AND b) OR c → P0. If false, check (d AND e) OR f → P1. If false, check e OR f → P2. If all false, use default P3.

## Retrieved Lessons
- mx-mx06-h15: Use standardized condition-evaluation logic for prioritization
- condition-evaluation-logic: Evaluate conditions in strict sequence (a-f)
- mx-mx06-h18: Reuse condition-evaluation-logic for priority determination

## Execution Checklist
1. Check if (a AND b) OR c → P0
   - a: Service failure reported (confirmed)
   - b: Customer business affected (confirmed)
   - c: No workaround available (confirmed)
2. If false, check (d AND e) OR f → P1
   - d: Deadline stated (November 10, 09:00)
   - e: Executive sender (Project Specialist, not executive)
   - f: Explicit urgent request ("This is urgent. Please act immediately")
3. If false, check e OR f → P2
4. If all false, default to P3

## Cautions
- Conditions must be evaluated in exact order (a-f)
- Sender role affects executive status (e)
- Deadline (d) and urgency (f) interact with other conditions
- Priority mapping: P0 > P1 > P2 > P3

Current observations and environment feedback always override this skill.