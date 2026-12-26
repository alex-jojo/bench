# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating six distinct facts (a-f) in a strict hierarchical order.

## Possible Strategies
1. Check if (a AND b AND c) → P0
2. Check if (a AND b) → P0 (if c is false)
3. Check if (d AND f) → P0
4. Check if (c AND d) → P1
5. Check if (e AND f) → P1
6. Check if (e AND f) → P2 (if lower conditions fail)
7. Check if (f) → P2
8. Check if (d) → P1
9. Check if (e) → P2
10. Default to P3

## Retrieved Lessons
- From mx-email-priority-evaluation-schema: Conditions must be evaluated in strict sequence with no fact reuse
- From MX-mx02-h04: Deadline alone (d) only justifies P1 if paired with urgent factors
- From MX-mx02-h11: (a AND b AND c) combination always triggers P0 regardless of other factors

## Execution Checklist
1. Identify facts from email:
   - a = Service failure (explicitly reported)
   - b = Business impact (customer work blocked)
   - c = No workaround (explicitly stated)
   - d = Deadline (not mentioned)
   - e = Executive sender (Chief Operating Officer)
   - f = Urgent request (asks for usual schedule, so false)

2. Apply evaluation sequence:
   - Condition 1: (a AND b AND c) → P0 (all true)
   - No need to evaluate lower conditions

## Cautions
- Must ensure each fact is used exactly once across conditions
- Strict evaluation order must be followed (higher conditions override lower ones)
- A deadline (d) alone does not justify P1 unless paired with other urgent factors
- Executive sender (e) alone does not justify P2 unless paired with urgent request (f)

Current observations and environment feedback always override this skill.