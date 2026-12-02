# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
1. Check for service failure (a). If true, assign P0.
2. Check if customer's business is affected (b). If true, assign P1.
3. Check if no workaround is available (c). If true, assign P2.
4. Check for a deadline (d). If true, assign P0.
5. Check if sender is an executive (e). If true, assign P0.
6. Check if sender explicitly asks for urgent action (f). If true, assign P0.
7. Default to P3 if none of the conditions are met.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Uses condition-based hierarchy for email priority. Conditions are evaluated in strict order (a → b → c → d → e → f), with deadlines and urgent requests overriding lower-priority conditions if true.

## Execution Checklist
- **Check a (Service failure)**: The email states the internal processing service is running normally → **False**.
- **Check b (Customer's business affected)**: The customer has confirmed their work is blocked → **True** → Assign **P1**.
- **Check c (No workaround available)**: A workaround is available → **False**.
- **Check d (Deadline)**: Delivery must be completed by 09:00 on November 10 → **True**, but **b is already true**, so this condition is not evaluated.
- **Check e (Executive sender)**: Sender is Chief Operating Officer → **True**, but **b is already true**, so this condition is not evaluated.
- **Check f (Urgent request)**: Sender explicitly says "This is urgent. Please act immediately..." → **True**, but **b is already true**, so this condition is not evaluated.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f). Deadlines (d) and urgent requests (f) override lower-priority conditions if true, but only if earlier conditions are false.
- The default (P3) applies only when none of the conditions are true.
- Current observations and environment feedback always override this skill.