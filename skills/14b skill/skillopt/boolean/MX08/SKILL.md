

## Priority Evaluation Procedure
1. Always evaluate conditions in the exact order specified (Condition 1 → Condition 2 → Condition 3)
2. For each condition, check if any of its component facts are true
3. If a condition is true, apply its corresponding priority and stop evaluation
4. If all conditions are false, apply the default priority (P3)

## Critical Fact Prioritization
- A stated deadline (d) always takes precedence over workaround availability (c)
- Explicit urgency requests (f) override normal scheduling requests
- Executive sender status (e) should be checked independently of other conditions

## Fact Validation Checklist
1. Confirm service failure status (a)
2. Verify business impact (b)
3. Check workaround availability (c)
4. Identify deadline presence (d)
5. Validate sender role (e)
6. Detect urgency requests (f)

## Urgency Signal Detection
For condition f: Explicit requests like "urgent," "immediate action," or "act now" set f=true. Requests to "follow usual schedule" or "acknowledge receipt" set f=false, even if deadlines exist or work is blocked.
