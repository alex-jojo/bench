# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using hierarchical condition checks based on service status, business impact, and sender role.

## Possible Strategies
Evaluate conditions in strict sequence: P0 (service failure + business impact + no workaround) > P1 (deadline + executive sender) > P2 (executive sender + urgency request) > P3 (default). Use the first matching condition.

## Retrieved Lessons
- **mx-email-priority-framework**: Confirms P0 requires all three facts (a, b, c) to be true. A workaround (¬c) prevents P0 even with service failure and business impact.
- **MX-mx12-h05**: Demonstrates that explicit requests to follow usual schedule (¬f) override deadlines (d) and executive status (e), resulting in P3.
- **MX-mx12-h20**: Shows that (b AND d) triggers P1 regardless of urgency request (f), as condition order determines priority.

## Execution Checklist
1. **Check for P0**:
   - Confirm service failure (a) is true
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If all three are true, assign P0

2. **Check for P1**:
   - Confirm deadline (d) is stated
   - Confirm sender is executive (e) is true
   - If both are true, assign P1

3. **Check for P2**:
   - Confirm sender is executive (e) is true
   - Confirm urgency request (f) is explicitly made
   - If both are true, assign P2

4. **Default to P3**:
   - If none of the above conditions are met, assign P3

## Cautions
- A workaround availability (¬c) prevents P0 even with service failure and business impact
- Deadlines (d) alone do not trigger P1 without executive sender (e)
- Urgency requests (f) only elevate priority when paired with executive sender (e)
- Explicit requests to follow usual schedule (¬f) override deadlines (d) and executive status (e)
- Condition order is strict: earlier conditions override later ones

Current observations and environment feedback always override this skill.