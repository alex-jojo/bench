# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
1. **Condition 1**: Check if (service failure AND business impact) OR no workaround is true. If true, assign **P0**.
2. **Condition 2**: If Condition 1 is false, check if (deadline AND executive sender) OR urgent request is true. If true, assign **P1**.
3. **Condition 3**: If Conditions 1 and 2 are false, check if executive sender OR urgent request is true. If true, assign **P2**.
4. **Default**: If all conditions are false, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluator**: Uses service failure (a), business impact (b), workaround (c), deadline (d), executive sender (e), and urgent request (f) conditions in sequence. Conditions must be evaluated in strict order (1 > 2 > 3). Priority mappings are fixed: P0 > P1 > P2 > P3. No condition overrides the priority of a higher-numbered condition. Deadline (d) and executive (e) conditions are secondary unless higher-priority conditions are false. Urgent request (f) overrides all except P0.

## Execution Checklist
- **Identify facts**: 
  - **Service failure (a)**: "internal processing service has failed" → **True**
  - **Business impact (b)**: "customer has confirmed that their work is proceeding normally and is unaffected" → **False**
  - **No workaround (c)**: "no workaround available for this request" → **True**
  - **Deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**
  - **Executive sender (e)**: "sender is Chief Operating Officer" → **True**
  - **Urgent request (f)**: "Please follow up on the usual schedule" → **False**
- **Apply conditions**:
  - **Condition 1**: (a AND b) OR c → (True AND False) OR True → False OR True → **True** → Assign **P0**
  - **Conditions 2 and 3**: Not evaluated due to Condition 1 being true
- **Output**: **P0**

## Cautions
- Conditions must be evaluated in strict order (1 > 2 > 3). Deadline (d) and executive (e) conditions are secondary unless higher-priority conditions are false. Urgent request (f) overrides all except P0. Current observations and environment feedback always override this skill.