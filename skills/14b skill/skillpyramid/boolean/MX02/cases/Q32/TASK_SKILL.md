# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined email conditions in a specific order to assign a priority level (P0-P3) based on organizational rules.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if service failure (a) and business impact (b) with no workaround (c) → P0
2. Check if deadline (d) and executive sender (e) → P0
3. Check if deadline (d) and urgent request (f) → P0
4. Check if executive sender (e) and urgent request (f) → P0
5. Check if service failure (a) and deadline (d) → P0
6. Check if service failure (a) and business impact (b) → P1
7. Check if urgent request (f) or no workaround (c) → P2
8. Check if deadline (d) or executive sender (e) → P1
9. Check if service failure (a) → P1
10. Check if business impact (b) → P1
11. Default to P3 if all conditions fail

## Retrieved Lessons
- **email-priority-condition-evaluation**: Structured condition evaluation framework for email prioritization
- **email-priority-evaluation-framework**: Hierarchical condition evaluation methodology
- **MX-mx02-h10**: Deadline and urgency handling patterns (d and f → P0)
- **MX-mx02-h06**: Deadline and urgency combination overrides lower-priority conditions
- **MX-mx02-h20**: Urgent request (f) or no workaround (c) triggers P2 unless higher conditions apply
- **MX-mx02-h13**: Executive urgency (e AND f) with service failure (a) and business impact (b) justifies P1

## Execution Checklist
1. Parse email content for all six facts (a-f):
   - a: Service failure
   - b: Business impact
   - c: No workaround
   - d: Deadline stated
   - e: Executive sender
   - f: Urgent request
2. Evaluate conditions in the following order:
   - If (a AND b AND c) → P0
   - If (d AND e) → P0
   - If (d AND f) → P0
   - If (e AND f) → P0
   - If (a AND d) → P0
   - If (a AND b) → P1
   - If (f OR c) → P2
   - If (d OR e) → P1
   - If (a) → P1
   - If (b) → P1
   - Default to P3 if none apply
3. Use the first true condition in the evaluation sequence to determine priority.

## Cautions
- Requires precise parsing of email content for all six facts
- Executive status and urgency requests must be explicitly confirmed in email text
- Conditions must be evaluated in strict sequence; no condition can override a previously evaluated true condition
- Default priority (P3) only applies when all conditions are false

Current observations and environment feedback always override this skill.