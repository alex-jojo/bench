# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies standardized condition-evaluation logic to determine email priority levels (P0-P3) based on service failure, customer impact, and urgent request conditions.

## Possible Strategies
Evaluate conditions in sequence using service failure (a), business impact (b), deadline (d), executive sender (e), and urgent request (f) to determine priority level.

## Retrieved Lessons
- mx-mx06-h15: Standardized condition-evaluation logic for priority levels
- condition-evaluation-logic: Sequential condition checking for priority determination
- mx-mx06-h18: Reuse of condition-evaluation-logic for standardized checking

## Execution Checklist
1. Check if (a AND b) OR c → P0
   - a: Service failure reported (internal processing service failed)
   - b: Customer business affected (customer work blocked)
   - c: No workaround available (workaround is available)
2. If false, check if (d AND e) OR f → P1
   - d: Stated deadline (delivery by 09:00 on November 10)
   - e: Executive sender (sender is Chief Operating Officer)
   - f: Explicit urgent request (request to follow usual schedule)
3. If false, check if e OR f → P2
4. If all false, use default P3

## Cautions
- Ensure conditions are evaluated in order; deadline (d) and executive sender (e) only override if earlier conditions are false
- Priority mapping: P0 > P1 > P2 > P3
- The sender's request to follow the usual schedule makes f false despite the stated deadline

Current observations and environment feedback always override this skill.