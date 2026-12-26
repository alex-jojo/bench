# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for an email based on predefined conditions in a specific order of evaluation.

## Possible Strategies
Evaluate conditions sequentially:
1. Check if all of (a: service failure, b: business impact, c: no workaround) are true → assign P0
2. If not, check if (d: deadline AND (e: executive OR f: urgent request)) is true → assign P1
3. If not, check if f: urgent request is true → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- From "email-priority-evaluation-logic": Conditions must be evaluated in strict sequence with the first true condition determining the priority.
- From "MX-mx11-h11": The presence of a deadline (d) and urgent request (f) can override other factors if conditions are met.
- From "MX-mx11-h06": A combination of service failure (a), business impact (b), and no workaround (c) explicitly triggers P0.
- From "MX-mx11-h07": Executive sender (e) might independently justify P0, but this is unconfirmed.

## Execution Checklist
1. **Check condition 1** (a AND b AND c):
   - a: Service failure? (True in this case)
   - b: Business impact? (False - customer work is unaffected)
   - c: No workaround? (True)
   - If all true → P0. If any false → proceed.

2. **Check condition 2** (d AND (e OR f)):
   - d: Deadline stated? (True - 09:00 on November 10)
   - e: Executive sender? (False - sender is Project Specialist)
   - f: Urgent request? (True - "This is urgent. Please act immediately")
   - If d is true and (e OR f) is true → P1.

3. **Check condition 3** (f):
   - If f is true but condition 2 not met → P2.

4. **Default**:
   - If none of the above conditions are met → P3.

## Cautions
- Conditions must be evaluated in strict sequence; earlier conditions override later ones.
- Executive sender (e) may have special weight but is not explicitly prioritized in the task structure.
- A deadline (d) alone does not justify higher priority without additional factors (e or f).
- The customer's business impact (b) being false (unaffected) prevents condition 1 from triggering P0.

Current observations and environment feedback always override this skill.