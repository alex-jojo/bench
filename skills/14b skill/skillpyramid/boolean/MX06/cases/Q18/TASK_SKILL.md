# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for service-related emails based on a structured evaluation of conditions in sequence.

## Possible Strategies
Evaluate conditions in strict order:
1. Check if service failure (a) and business impact (b) are both true → P0
2. If not, check if no workaround (c) and deadline (d) are both true → P1
3. If not, check if deadline (d) or urgent request (f) is true → P2
4. Default to P3 if none apply

## Retrieved Lessons
- From **hierarchical-priority-evaluation-framework**: Conditions must be evaluated in strict sequence with P0 being highest priority when service failure and business impact are both true.
- From **MX-mx06-h15**: A case where (b AND c) mapped to P1, but this case has c = false so that rule doesn't apply.
- From **MX-mx06-h20**: Service failure alone (a = true) does not trigger P0 unless business impact (b) is also true.

## Execution Checklist
1. Parse email content to identify:
   - a (service failure): "internal processing service has failed"
   - b (business impact): "customer has confirmed that their work is blocked"
   - c (no workaround): "workaround is available" → c = false
   - d (deadline): "delivery must be completed by 09:00 on November 10"
   - e (executive sender): "Project Specialist" → e = false
   - f (urgent request): "follow up on the usual schedule" → f = false

2. Evaluate conditions in sequence:
   - Condition 1: (a AND b) = (true AND true) → true → assign **P0**
   - If Condition 1 is false, check Condition 2: (c AND d) = (false AND true) → false
   - If Condition 2 is false, check Condition 3: (d OR f) = (true OR false) → true → assign **P2**
   - If all conditions false, assign **P3**

3. Final priority: **P0** based on Condition 1 being true.

## Cautions
- The sender's role (e) and urgency request (f) do not override the primary condition hierarchy.
- A service failure (a) alone does not trigger P0 unless business impact (b) is also true.
- The default (P3) only applies when no conditions are met.

Current observations and environment feedback always override this skill.