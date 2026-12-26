# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) of an email based on a structured sequence of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
Apply hierarchical conditions in sequence:
1. **P0 Check**: Confirm if all three conditions are met: service failure (a), business impact (b), and no workaround (c). If true, assign **P0**.
2. **P1 Check**: If not, check if either (business impact and no workaround) or a deadline (d) is present. If true, assign **P1**.
3. **P2 Check**: If not, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.
4. **P3 Default**: If none of the above conditions apply, default to **P3**.

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Structured hierarchy of P0-P3 conditions.
- **priority-evaluation-framework**: Sequential evaluation of business impact, deadlines, and executive urgency.
- **MX-mx01-h12**: Deadline and workaround availability checks; note that if condition 2 requires `f` to be true for P1, prioritize P2 instead.

## Execution Checklist
1. **Identify facts**:
   - **a** (service failure): False (service is running normally).
   - **b** (business impact): True (customer's work is blocked).
   - **c** (no workaround): False (workaround is available).
   - **d** (deadline): True (delivery must be completed by 09:00 on November 10).
   - **e** (executive sender): True (sender is COO).
   - **f** (urgent request): False (sender asks to follow usual schedule).

2. **Evaluate conditions**:
   - **Condition 1 (P0)**: `a AND b AND c` → False (a is false).
   - **Condition 2 (P1)**: `(b AND c) OR d` → `(true AND false) OR true` → True.
   - **Condition 3 (P2)**: `e OR f` → `true OR false` → True (but only evaluated if conditions 1 and 2 are false).

3. **Assign priority**:
   - The first true condition is **Condition 2 (P1)**, so assign **P1**.

## Cautions
- Strictly follow condition evaluation order (P0 > P1 > P2 > P3).
- Deadline (d) applies regardless of proximity.
- Executive sender (e) only triggers P2 if no higher priority conditions apply.
- "Follow usual schedule" explicitly negates urgency request (f).
- If feedback indicates P1 is incorrect (e.g., in cases where `f` is false but `e` is true), prioritize P2 instead of P1.

Current observations and environment feedback always override this skill.