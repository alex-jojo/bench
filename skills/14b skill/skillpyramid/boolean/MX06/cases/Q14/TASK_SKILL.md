# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority levels (P0-P3) to service-related emails using a three-step condition hierarchy with executive/urgency modifiers.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if (a AND b) → P0
2. If not, check if (c AND d) → P1
3. If not, check if (d OR f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- From MX-mx06-h15: When customer work is blocked (b) and no workaround exists (c), P1 is appropriate if conditions align.
- From hierarchical-priority-evaluation-framework: Conditions must be evaluated in strict sequence with urgency (f) as a key modifier.
- From MX-mx06-h03: Explicit urgency requests (f) trigger P2 even if other conditions are not fully met.

## Execution Checklist
1. Parse email for facts:
   - a: Service failure? (False: "service is running normally")
   - b: Customer business affected? (True: "work is blocked")
   - c: No workaround available? (True: "no workaround available")
   - d: Deadline stated? (False: "no delivery date agreed")
   - e: Executive sender? (False: "Project Specialist" role)
   - f: Urgent request? (True: "This is urgent. Please act immediately")

2. Evaluate conditions in order:
   - Condition 1: (a AND b) → False (a is false)
   - Condition 2: (c AND d) → False (d is false)
   - Condition 3: (d OR f) → True (f is true)

3. Assign priority based on first true condition:
   - Condition 3 is true → Assign **P2**

## Cautions
- Ensure each of the six facts (a-f) is used exactly once across conditions.
- Avoid assuming executive status (e) when not explicitly stated.
- Urgency requests (f) override usual scheduling unless explicitly denied.
- If feedback indicates discrepancies, verify whether explicit urgency (f) should be considered valid in edge cases.

Current observations and environment feedback always override this skill.