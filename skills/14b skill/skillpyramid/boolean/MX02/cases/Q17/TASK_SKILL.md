# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using organizational policy conditions involving service failures, business impact, deadlines, and sender roles.

## Possible Strategies
1. Check for service failure (a) and business impact (b) with no workaround (c) for P0
2. Evaluate deadline (d) with urgent request (f) or no workaround (c) for P0/P1
3. Confirm executive sender (e) with urgent request (f) for P1/P2
4. Default to P3 if no conditions apply

## Retrieved Lessons
- From mx-email-priority-evaluation-schema: Deadline (d) requires pairing with urgent factors (f or c) to justify P1
- From MX-mx02-h04: A deadline alone (d) without other urgent factors defaults to P3
- From MX-mx02-h02: Executive sender (e) with deadline (d) may justify higher priority even without business impact

## Execution Checklist
1. **Identify Facts**: 
   - a = Service failure? (False - service is normal)
   - b = Business impact? (False - customer work unaffected)
   - c = No workaround? (False - workaround available)
   - d = Deadline specified? (True - 09:00 Nov 10)
   - e = Executive sender? (True - COO)
   - f = Urgent request? (False - "usual schedule" requested)

2. **Apply Conditions**:
   - Condition 1: (a AND b AND c) → P0? No
   - Condition 1: (a AND b) → P0? No
   - Condition 1: (d AND f) → P0? No (f is false)
   - Condition 1: (c AND d) → P1? No (c is false)
   - Condition 1: (e AND f) → P1? No (f is false)

   - Condition 2: (e AND f) → P1? No
   - Condition 2: (c AND d) → P1? No
   - Condition 2: (f) → P2? No

   - Condition 3: (d) → P1? Yes (deadline exists)

3. **Final Decision**: Assign P1 due to the presence of a deadline (d) with no higher-priority conditions met.

## Cautions
- A deadline (d) alone does not justify P1 unless paired with urgent factors (f or c)
- Executive sender (e) without urgent request (f) may not elevate priority beyond P1
- Always verify that all six facts (a-f) are mutually exclusive across conditions

Current observations and environment feedback always override this skill.