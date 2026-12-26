# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency using a structured evaluation of six distinct facts (a-f) across three ordered conditions.

## Possible Strategies
1. Check for critical failure + business impact (a AND b)
2. Evaluate deadline + executive request (d AND e)
3. Consider workaround availability (c) and fallback to deadline (d) for P1
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **mx-email-priority-evaluation-schema**: Defines condition structure with strict evaluation order and fact usage constraints
- **mx-priority-evaluation-logic**: Emphasizes deadline (d) and executive sender (e) as key factors for P1/P2
- **MX-mx02-abstract-priority-logic**: Confirms deadline (d) alone justifies P1 in condition 3 if no higher conditions apply

## Execution Checklist
1. **Fact Identification**:
   - a = Service failure? (False - service is normal)
   - b = Business impact? (True - customer work blocked)
   - c = No workaround? (False - workaround available)
   - d = Deadline specified? (True - 09:00 Nov 10)
   - e = Executive sender? (True - COO)
   - f = Urgent request? (False - "usual schedule" requested)

2. **Condition Evaluation**:
   - **Condition 1**:
     - (a AND b AND c)? No
     - (a AND b)? No (a false)
     - (d AND f)? No (f false)
     - (c AND d)? No (c false)
     - (e AND f)? No (f false)
   - **Condition 2**:
     - (e AND f)? No
     - (c AND d)? No
     - (f)? No
   - **Condition 3**:
     - (d)? Yes → Assign **P1**
     - (e)? Not needed as d was true first

3. **Final Decision**:
   - Priority: **P1** (deadline specified by executive sender with business impact)

## Cautions
- Must strictly follow condition evaluation order (1 → 2 → 3)
- Deadline (d) alone justifies P1 in condition 3 if no higher conditions apply
- Executive sender (e) requires pairing with f (urgent request) for P1 in condition 1
- Workaround availability (c) reduces urgency but doesn't override deadlines

Current observations and environment feedback always override this skill.