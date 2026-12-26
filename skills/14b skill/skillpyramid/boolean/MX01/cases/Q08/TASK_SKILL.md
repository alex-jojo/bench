# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) using a hierarchical evaluation of service failure, business impact, workaround availability, deadlines, and urgency signals.

## Possible Strategies
Evaluate three ordered conditions in sequence:
1. **P0 Check**: Confirm if all three conditions are met: service failure (a), business impact (b), and no workaround (c). If true, assign **P0**.
2. **P1 Check**: If not, check if either (business impact and no workaround) or a deadline (d) is present. If true, assign **P1**.
3. **P2 Check**: If not, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.
4. **P3 Default**: If none of the above conditions apply, default to **P3**.

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Structured hierarchy of P0-P3 conditions ensures strict evaluation order.
- **priority-evaluation-framework**: Sequential condition checks for priority levels prevent misclassification.
- **email-priority-evaluation-framework**: Hierarchical framework with service failure, business impact, deadlines, etc., ensures consistent classification.
- **MX-mx01-h20**: Urgent requests (f) override default priority when no critical failure is present.
- **MX-mx01-h12**: Deadlines (d) and executive senders (e) may require explicit f validation for P1/P2 mapping.
- **MX-mx01-h13**: Service failure + business impact + no workaround (a, b, c) may not always trigger P0 if policy constraints exist.

## Execution Checklist
1. **Check for P0**:
   - Is the email reporting a service failure (a = true)?
   - Is the customer's business affected (b = true)?
   - Is no workaround available (c = true)?
   - If all three are true, assign **P0**.

2. **Check for P1**:
   - If P0 is false, is either (b = true AND c = true) OR d = true (deadline stated)?
   - If true, assign **P1**.

3. **Check for P2**:
   - If P1 is false, is the sender an executive (e = true) OR does the sender explicitly request urgent action (f = true)?
   - If true, assign **P2**.

4. **Default to P3**:
   - If none of the above conditions apply, assign **P3**.

## Cautions
- **Strict Evaluation Order**: Conditions must be evaluated in sequence (P0 > P1 > P2 > P3). Higher-priority conditions must be checked first.
- **Workaround Availability**: A workaround (¬c) mitigates urgency but does not override deadlines (d) or executive requests (e).
- **Urgency Requests**: A "follow usual schedule" request (¬f) explicitly disqualifies P2/P1 even if deadlines or executive senders are present.
- **Executive Sender (e)**: Alone does not override urgency requests (f) unless combined with other factors.
- **Ambiguity in Policy**: Some cases (e.g., a, b, c true but P3 assigned) suggest potential gaps in policy logic that require further clarification.

Current observations and environment feedback always override this skill.