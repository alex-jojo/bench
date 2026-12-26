# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict condition evaluation sequence based on service status, business impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in strict order:
1. Check if **service failure (a)**, **business impact (b)**, and **no workaround (c)** are all true → assign **P0**
2. If not, check if **deadline (d)** is true and either **executive sender (e)** or **urgent request (f)** is true → assign **P1**
3. If not, check if **urgent request (f)** is true → assign **P2**
4. If none apply, default to **P3**

## Retrieved Lessons
- **email-priority-evaluation-logic** provides explicit condition hierarchy: P0 requires a+b+c, P1 requires d+(e/f), P2 requires f alone
- **MX-mx11-h17** confirms that **blocked business (b)** and **no workaround (c)** are sufficient for P0 when combined with service failure (a)
- **MX-mx11-h06** validates that **a+b+c** overrides deadlines (d) and sender status (e/f) for P0 assignment

## Execution Checklist
1. **Check for P0**:
   - Confirm **a (service failure)** is true
   - Confirm **b (business impact)** is true
   - Confirm **c (no workaround)** is true
   - If all true, assign **P0**

2. **Check for P1**:
   - Confirm **d (deadline)** is true
   - Check if **e (executive sender)** is true OR **f (urgent request)** is true
   - If both d and (e/f) are true, assign **P1**

3. **Check for P2**:
   - Confirm **f (urgent request)** is true
   - If true but P1 conditions not met, assign **P2**

4. **Default to P3** if none of the above conditions are met

## Cautions
- Must strictly follow condition evaluation order; higher priority conditions must be checked first
- **Deadline (d)** alone does not justify higher priority without additional factors (e/f)
- **Executive sender (e)** status only affects condition 2 and 3
- **Service normalcy (¬a)** prevents P0 assignment even with b and c
- **Urgent request (f)** may be overridden by P0 or P1 conditions

Current observations and environment feedback always override this skill.