# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a structured evaluation of six distinct facts (a-f) in sequence, as defined by organizational policy.

## Possible Strategies
Apply ordered conditions to determine priority:
1. Check for (a AND b AND c) → P0
2. Check for (a AND b) → P0 (if c is false)
3. Check for (d AND f) → P0
4. Check for (c AND d) → P1
5. Check for (e AND f) → P1
6. If Condition 1 fails, check (e AND f) → P1
7. If Condition 2 fails, check (c AND d) → P1
8. If Condition 3 fails, check (f) → P2
9. If Condition 4 fails, check (d) → P1
10. If Condition 5 fails, check (e) → P2
11. Default to P3 if no conditions match

## Retrieved Lessons
- **mx-email-priority-evaluation-schema**: Defines condition structure for priority evaluation with strict evaluation order
- **mx-priority-evaluation-logic**: Implements ordered condition checking with hierarchical priority rules
- **MX-mx02-abstract-priority-logic**: Provides abstract framework for priority assignment with clear evaluation sequence
- **MX-mx02-h04**: Confirms deadline (d) requires pairing with urgent factors (a, b, c, e, or f) to justify P1 or P0
- **MX-mx02-h11**: Validates that (a AND b AND c) combination always triggers P0 regardless of other factors
- **MX-mx02-h07**: Highlights that executive sender (e) and deadline (d) combination can trigger P0 even without service failure

## Execution Checklist
1. Parse email for the six facts:
   - a = Service failure
   - b = Business impact
   - c = No workaround
   - d = Deadline specified
   - e = Executive sender
   - f = Urgent action requested

2. Evaluate conditions in strict order:
   - If (a AND b AND c) is true → Assign P0
   - Else if (a AND b) is true (with c false) → Assign P0
   - Else if (d AND f) is true → Assign P0
   - Else if (c AND d) is true → Assign P1
   - Else if (e AND f) is true → Assign P1
   - If Condition 1-2 fail:
     - If (e AND f) is true → Assign P1
     - Else if (c AND d) is true → Assign P1
     - Else if (f) is true → Assign P2
   - If Conditions 1-2 fail:
     - If (d) is true → Assign P1
     - Else if (e) is true → Assign P2
   - Default to P3 if no conditions match

3. Ensure each fact is used exactly once across all conditions
4. Confirm the first true condition determines the priority
5. Validate that P3 is only applied when no conditions are met

## Cautions
- Conditions must be evaluated in strict sequence (1 → 2 → 3)
- No fact may be reused across conditions
- Deadline (d) alone does not justify P1 unless paired with other urgent factors
- Executive sender (e) alone does not justify P2 unless paired with urgent request (f)
- Service failure (a) with business impact (b) and no workaround (c) always triggers P0
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.