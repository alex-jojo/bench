# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if service failure (a) + business impact (b) + no workaround (c) → assign **P0**
2. If not, check if business impact (b) OR no workaround (c) OR deadline (d) → assign **P1**
3. If not, check if executive sender (e) OR urgent request (f) → assign **P2**
4. Default to **P3** if none of the above conditions are met

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Confirms strict hierarchical evaluation of a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request).
- **email-priority-determination**: Reinforces that higher conditions (P0/P1) override lower ones (P2/P3), and default P3 only applies when no conditions are met.
- **MX-mx04-h03**: Validates that when b (customer affected) and c (no workaround) are true, priority is **P1**, even with an urgent request (f).

## Execution Checklist
1. **Check for P0**: 
   - Confirm if service failure (a) is true (service not functioning)
   - Confirm business impact (b) is true (customer work blocked)
   - Confirm no workaround (c) is true (no alternative solution)
   - If all true → assign **P0**

2. **Check for P1**:
   - If business impact (b) is true OR no workaround (c) is true OR deadline (d) is stated → assign **P1**
   - This overrides P2/P3 conditions

3. **Check for P2**:
   - If executive sender (e) is true OR urgent request (f) is explicitly stated → assign **P2**
   - Only evaluated if P0/P1 conditions are false

4. **Default to P3**:
   - If none of the above conditions are met → assign **P3**

## Cautions
- **Strict Evaluation Order**: Always evaluate conditions in sequence (P0 > P1 > P2 > P3). Higher conditions override lower ones.
- **Urgent Requests vs Deadlines**: An explicit urgent request (f) does not override P1 conditions unless P0 and P1 are false.
- **Sender Role Accuracy**: Verify if sender is an executive (e) based on role in email header (e.g., "Executive" or "VP" in title).
- **Workaround Availability**: Confirm "no workaround" (c) is explicitly stated, not inferred.

Current observations and environment feedback always override this skill.