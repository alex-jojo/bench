# Determine Email Priority Based on Conditions and Default

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process to determine urgency based on service failure, customer impact, workaround availability, and executive/urgent request factors.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   - If the sender is an executive (e) or explicitly asks for urgent action (f), apply the logic from **MX-mx08-h02**.
   - Otherwise, default to **P3**.

## Retrieved Lessons
- **determine-email-priority-based-on-conditions-and-default**: Evaluate service failure, customer impact, workaround availability, and executive/urgent request factors in order.
- **mx-mx08-h02**: Evaluate service failure, customer impact, workaround availability, and executive/urgent request factors in order.
- **mx-mx08-h04**: Evaluate service failure, customer impact, workaround availability, and executive/urgent request factors in order.

## Execution Checklist
1. **Check service failure (a)**: The email states the internal processing service has failed. ✅ True.
2. **Check customer business impact (b)**: The customer's work is blocked. ✅ True.
3. **Check no workaround (c)**: A workaround is available. ❌ False.
4. **Check deadline (d)**: Delivery must be completed by 09:00 on November 10. ✅ True.
5. **Check sender role (e)**: Sender is an executive (Chief Operating Officer). ✅ True.
6. **Check urgent request (f)**: "This is urgent. Please act immediately." ✅ True.

Since condition **a** is true, the priority is **P0**.

## Cautions
- Conditions (a, b, c) must be evaluated in order. If any condition is true, assign the corresponding priority.
- Ensure all six facts (a-f) are used exactly once across the three conditions.
- Current observations and environment feedback always override this skill.