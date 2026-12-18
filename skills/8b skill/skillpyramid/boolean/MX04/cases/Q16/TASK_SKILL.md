# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and urgency factors as defined by organizational policy.

## Possible Strategies
1. **Check for service failure (a)**: If true, assign **P0** (highest priority)
2. **Check for business impact (b) and no workaround (c), or deadline (d)**: If true, assign **P1**
3. **Check for executive sender (e) or urgent request (f)**: If true, assign **P2**
4. **Default**: If all conditions are false, assign **P3** (lowest priority)

## Retrieved Lessons
- **Condition 1 (a)**: Service failure directly triggers **P0** (MX-mx04-h14, MX-mx04-h18)
- **Condition 2 (b/c/d)**: Business impact with no workaround or deadline triggers **P1** (MX-mx04-h16, MX-mx04-h18)
- **Condition 3 (e/f)**: Executive sender or urgent request triggers **P2** (MX-mx04-h15, MX-mx04-h16)
- **Default (P3)**: No conditions met defaults to **P3** (MX-mx04-h04)

## Execution Checklist
- **Check Condition 1**: Is there a service failure (a)? 
  - If **true**, assign **P0** and stop evaluation.
- **Check Condition 2**: Is there business impact (b) with no workaround (c), or a deadline (d)?
  - If **true**, assign **P1** and stop evaluation.
- **Check Condition 3**: Is the sender an executive (e) or is there an urgent request (f)?
  - If **true**, assign **P2** and stop evaluation.
- **Default**: If all conditions are false, assign **P3**.

## Cautions
- **Condition Order**: Conditions must be evaluated in strict order (a → b/c/d → e/f). No condition can override a higher-priority condition that was already true.
- **Deadline (d)**: Only considered if earlier conditions are false.
- **Urgent Request (f)**: Overrides usual schedule but only if earlier conditions are false.
- **Executive Sender (e)**: Only matters in Condition 3 if earlier conditions are false.

Current observations and environment feedback always override this skill.