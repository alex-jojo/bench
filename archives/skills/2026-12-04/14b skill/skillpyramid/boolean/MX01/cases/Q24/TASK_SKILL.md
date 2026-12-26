# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) using a hierarchical evaluation of service failure, business impact, workaround availability, deadlines, executive involvement, and urgency.

## Possible Strategies
Evaluate conditions in strict order: 
1. Executive sender (e) → P0
2. Urgent request (f) with a/b/d → P0, else P2
3. Critical failure (a+b+c) → P0
4. Deadline (d) → P1
5. Workaround (c) → P2
6. Default → P3

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Executive override (e) takes precedence over all other conditions, ensuring P0 for emails from executives regardless of other factors.
- **MX-mx01-h03**: Urgent requests (f) paired with service failure (a) or business impact (b) reinforce P0 classification even with available workarounds (c).
- **MX-mx01-h05**: Executive involvement (e) combined with deadlines (d) can justify P2 even without business impact (¬b) or urgent requests (¬f).

## Execution Checklist
1. **Parse email content** for explicit mentions of:
   - Service failure (a)
   - Business impact (b)
   - Workaround availability (c)
   - Deadline (d)
   - Executive sender (e)
   - Urgent request (f)

2. **Evaluate conditions in strict order**:
   - If **e** is true → Assign **P0**
   - Else if **f** is true:
     - If paired with **a**, **b**, or **d** → Assign **P0**
     - Else → Assign **P2**
   - Else if **a**, **b**, and **c** are all true → Assign **P0**
   - Else if **d** is true → Assign **P1**
   - Else if **c** is true → Assign **P2**
   - Else → Assign **P3**

3. **Verify**:
   - Ensure no lower-priority conditions override higher ones (e.g., deadlines (d) cannot override executive involvement (e))
   - Confirm **P3** is only used when no conditions apply

## Cautions
- Strictly follow the ordered condition evaluation sequence; do not reverse or skip steps.
- Default to **P3** only when no conditions are explicitly met.
- Avoid conflating deadline proximity with urgency flags (f) unless explicitly stated.
- Executive involvement (e) takes precedence over all other conditions, including deadlines (d) and urgent requests (f).

Current observations and environment feedback always override this skill.