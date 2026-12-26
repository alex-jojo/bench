# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a strict hierarchical evaluation of service failure, business impact, workaround availability, deadlines, and explicit urgency requests.

## Possible Strategies
1. Check for P0: Service failure (a), business impact (b), and no workaround (c) all true.
2. Check for P1: Either (explicit urgency request (f) + deadline (d)) or (business impact (b) + deadline (d)).
3. Check for P2: Deadline (d) alone if no higher conditions apply.
4. Default to P3 if none of the above conditions are met.

## Retrieved Lessons
- **hierarchical-email-priority-evaluation-pattern**: Confirms that P1 is triggered by (b + d) even without explicit urgency (f).
- **MX-mx08-h06**: Validates that (b + d) combination warrants P1 priority regardless of workaround availability.
- **MX-mx08-h18**: Reinforces that business impact (b) and workaround status (c) are critical for P0/P1 decisions.

## Execution Checklist
1. **Parse Email Content**:
   - Identify if service failure (a) is reported.
   - Confirm if customer business is affected (b).
   - Check if workaround is available (c).
   - Note if deadline is stated (d).
   - Verify sender role (e) and urgency request (f).

2. **Evaluate Conditions in Sequence**:
   - **P0 Check**: If a, b, and c are all true → Assign **P0**.
   - **P1 Check**: If (f and d) or (b and d) → Assign **P1**.
   - **P2 Check**: If d is true and no higher conditions apply → Assign **P2**.
   - **Default**: If none apply → Assign **P3**.

3. **Final Priority Assignment**:
   - For this email: 
     - a = true (service failure), b = true (business impact), c = false (workaround exists), d = true (deadline), e = false (non-executive), f = false (no urgency request).
     - P0 conditions not met (c is false).
     - P1 conditions met (b and d are true).
     - Assign **P1**.

## Cautions
- Always evaluate conditions in strict sequence (P0 > P1 > P2 > P3).
- Explicit urgency (f) is not required for P1 if business impact (b) and deadline (d) are present.
- Sender role (e) only affects P2 if no higher conditions apply.
- Workaround availability (c) directly impacts P0 eligibility but not P1.

Current observations and environment feedback always override this skill.