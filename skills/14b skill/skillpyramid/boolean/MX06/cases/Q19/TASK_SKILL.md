# Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for service-related emails based on a structured evaluation of conditions in sequence.

## Possible Strategies
Evaluate three ordered conditions:
1. Check if service failure (a) AND business impact (b) → P0
2. Check if no workaround (c) AND deadline (d) → P1
3. Check if deadline (d) OR urgent request (f) → P2
Default to P3 if none apply

## Retrieved Lessons
- **hierarchical-priority-evaluation-framework**: Three-step condition hierarchy with executive/urgency modifiers. Conditions must be evaluated in strict sequence.
- **priority-evaluation-hierarchy**: Executive sender (e) and urgency (f) modify but do not override the primary condition hierarchy.
- **MX-mx06-h03**: When f is explicitly stated, prioritize P2 even if b is false. If f is ambiguous, default to P3.

## Execution Checklist
1. **Check for service failure and business impact**:
   - If service failure (a) is true AND business affected (b) is true → Assign **P0**
   - Current email: a = False (service normal), b = False (business unaffected) → Skip to next condition

2. **Check for workaround and deadline**:
   - If no workaround (c) is true AND deadline (d) is true → Assign **P1**
   - Current email: c = False (workaround available), d = False (no deadline) → Skip to next condition

3. **Check for deadline or urgent request**:
   - If deadline (d) is true OR urgent request (f) is true → Assign **P2**
   - Current email: d = False, f = True (explicit urgency) → Assign **P2**

4. **Default to P3** if none of the above conditions are met

## Cautions
- Conditions must be evaluated in strict sequence; do not skip earlier conditions even if later ones are true.
- Executive sender (e) status may influence urgency interpretation but does not override the condition hierarchy.
- If urgency (f) is ambiguous (e.g., "please follow usual schedule"), treat f as false even if a deadline is near.
- Ensure accurate fact extraction from email content (e.g., distinguishing "workaround available" from "no workaround").

Current observations and environment feedback always override this skill.