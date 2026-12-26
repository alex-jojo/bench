# Email Priority Determination Hierarchical

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a strict hierarchical evaluation of six explicit facts (a-f) based on the organization's policy.

## Possible Strategies
Evaluate conditions in the order: a → b → c → d → e → f. Assign priority based on the first true condition. Default to P3 if no conditions match.

## Retrieved Lessons
- **email-priority-hierarchy-abstract-framework**: Conditions must be evaluated in strict sequence (a → b → c → d → e → f). Higher-priority conditions override lower ones.
- **email-priority-determination-via-condition-hierarchy**: Urgent action requests (f) alone can trigger P0, but deadlines (d) require additional factors (e.g., executive sender) to justify higher priority.
- **MX-mx12-h02**: A deadline (d) without service failure (¬a) or customer impact (¬b) does not justify P2; defaults to P3.

## Execution Checklist
1. **Check for service failure (a) and urgent request (f)**:
   - If **a AND f** → Assign **P0** (highest urgency).
2. **Check for customer impact (b), no workaround (c), and deadline (d)**:
   - If **b AND c AND d** → Assign **P1**.
3. **Check for executive sender (e) and urgent request (f)**:
   - If **e AND f** → Assign **P0**.
4. **Check for deadline (d) and executive sender (e)**:
   - If **d AND e** → Assign **P1**.
5. **Check for urgent request (f)**:
   - If **f** → Assign **P0**.
6. **Default to P3** if none of the above conditions are met.

## Cautions
- **Condition Precedence**: Always evaluate conditions in the exact sequence (a → b → c → d → e → f). Lower-priority conditions cannot override higher ones.
- **Workaround Availability**: If a workaround exists (¬c), deadlines (d) or executive involvement (e) alone do not justify higher priority.
- **Urgency Requests**: An explicit request for urgent action (f) can trigger P0 even without service failure (a) or customer impact (b).
- **Default Priority**: Assign P3 only when all conditions are explicitly false, especially if no urgency request (f) or deadline (d) is present.

Current observations and environment feedback always override this skill.