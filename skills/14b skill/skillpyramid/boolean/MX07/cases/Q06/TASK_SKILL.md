# Email Priority Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the urgency priority (P0-P3) of an email by evaluating three ordered conditions in sequence, with higher-priority conditions overriding lower ones.

## Possible Strategies
1. Parse email content to identify presence of service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), and urgent request (f).
2. Evaluate conditions in strict order: 
   - Condition 1: Service failure (a) → P0
   - Condition 2: (Business impact AND no workaround) OR deadline (d) → P1
   - Condition 3: Executive sender AND urgent request (e AND f) → P2
3. Assign P3 if none of the conditions apply.

## Retrieved Lessons
- **condition-based-email-priority-assignment**: Provides foundation for fact-based condition evaluation. Service failure (a) alone triggers P0, regardless of other factors.
- **hierarchical-email-priority-rule-system**: Defines structured condition ordering. Deadline (d) alone is sufficient for P1, and executive sender (e) requires urgent request (f) to trigger P2.
- **MX-mx07-h15**: Emphasizes that P3 is the default when no higher conditions apply, even if deadline (d) or executive sender (e) is present without other factors.

## Execution Checklist
1. **Check for Service Failure (a)**:
   - If email explicitly reports a service failure (e.g., "internal processing service has failed") → Assign **P0** immediately.

2. **Evaluate Business Impact and Deadline (Condition 2)**:
   - If **(b AND c)** is true (customer business affected + no workaround) OR **d** is true (deadline stated) → Assign **P1**.
   - Note: Deadline (d) alone is sufficient for P1.

3. **Check for Executive Urgency (Condition 3)**:
   - If **e** (sender is executive) AND **f** (explicit urgent request) → Assign **P2**.
   - Executive sender (e) **without** urgent request (f) does **not** trigger P2.

4. **Default to P3**:
   - If none of the above conditions are met → Assign **P3**.

## Cautions
- **Strict Order Evaluation**: Conditions must be evaluated in sequence; higher-priority conditions (P0 > P1 > P2) override lower ones.
- **Service Failure Precedence**: A service failure (a) takes precedence over all other conditions, even if business impact or deadline is absent.
- **Urgent Request Requirement**: Executive sender (e) alone is insufficient for P2; must be paired with explicit urgent request (f).
- **Deadline Sufficiency**: A deadline (d) alone is sufficient for P1, regardless of business impact or workaround status.

Current observations and environment feedback always override this skill.