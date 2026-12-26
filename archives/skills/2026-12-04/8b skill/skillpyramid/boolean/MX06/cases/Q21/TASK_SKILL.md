# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) using organizational policy based on service failure, customer impact, deadlines, executive sender status, and urgent requests.

## Possible Strategies
1. Evaluate conditions in sequence using the organizational policy framework
2. Check for service failure (a) and customer impact (b) first
3. Verify deadline (d) and executive status (e) next
4. Confirm urgent request (f) as the final check
5. Default to P3 if all conditions are false

## Retrieved Lessons
- Use standardized condition-evaluation logic from condition-evaluation-logic for priority determination
- Evaluate conditions in strict sequence: (a AND b) OR c → P0, (d AND e) OR f → P1, e OR f → P2
- Default to P3 only when all conditions (a-f) are false
- Executive senders (e) and urgent requests (f) elevate priority independently

## Execution Checklist
- Check if (a AND b) OR c → P0
- If false, check if (d AND e) OR f → P1
- If false, check if e OR f → P2
- If all false, use default P3

## Cautions
- Conditions must be evaluated in strict order
- Executive status (e) alone can elevate priority to P2
- Urgent requests (f) require explicit wording like "immediate action" or "urgent"
- Default to P3 only when all conditions are unmet
- Verify deadlines (d) and workarounds (c) explicitly

Current observations and environment feedback always override this skill.