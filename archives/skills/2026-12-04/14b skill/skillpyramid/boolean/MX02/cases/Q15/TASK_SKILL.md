# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical evaluation of six predefined conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) per organizational policy.

## Possible Strategies
Evaluate conditions in strict sequence:
1. Check for service failure + business impact + no workaround (a+b+c) → P0
2. Check for deadline with executive sender (d+e) or urgent request with business impact (f+b) → P0
3. Check for urgent request (f) or no workaround (c) → P2
4. Check for deadline (d) or executive sender (e) → P1
5. Check for service failure (a) or business impact (b) → P1
6. Default to P3 if all conditions fail

## Retrieved Lessons
- From `email-priority-condition-evaluation`: Conditions must be evaluated in strict sequence, with P3 as the fallback when no conditions apply.
- From `MX-mx02-h10`: A deadline (d) combined with an urgent request (f) from an executive (e) triggers P0, even if service is normal (¬a) and a workaround exists (¬c).
- From `MX-mx02-h06`: When both deadline (d) and urgent request (f) are present, the priority must be P0, overriding lower conditions.

## Execution Checklist
1. Parse email content to identify presence of each of the six facts (a-f)
2. Evaluate conditions in strict sequence:
   - If (a AND b AND c) → Assign P0
   - Else if (d AND e) OR (f AND b) → Assign P0
   - Else if (f OR c) → Assign P2
   - Else if (d OR e) → Assign P1
   - Else if (a OR b) → Assign P1
   - Else → Assign P3
3. Ensure each of the six facts (a-f) is used exactly once across conditions
4. Maintain strict evaluation order to avoid overriding higher-priority conditions

## Cautions
- Do not assume facts not explicitly stated in the email content
- Ensure each of the six facts (a-f) is used exactly once across all conditions
- Strictly follow evaluation sequence to avoid misclassification
- Executive sender (e) and urgent request (f) together override lower conditions
- Default to P3 only when all conditions are false

Current observations and environment feedback always override this skill.