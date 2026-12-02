# Email Priority Determinant

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority based on service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent action (f) using the organization's priority policy.

## Possible Strategies
1. Check if service failure (a) and customer impact (b) are both true → **P0**
2. If no workaround (c) is required → **P2**
3. If a deadline (d) is stated → **P1**
4. If sender is executive (e) or urgent action (f) is requested → **P1**
5. Default to **P3** if none of the above conditions are met

## Retrieved Lessons
- **mx-mx02-h06**: Service failure (a) and customer impact (b) trigger **P0** regardless of other conditions.
- **priority-determinant-e-d**: Executive sender (e) or deadline (d) set **P1**.
- **mx-mx02-h05**: Urgent request (f) with deadline (d) overrides to **P2**.
- **mx-mx02-h11**: Confirmed service failure (a) and customer impact (b) force **P0**.

## Execution Checklist
1. **Check service failure (a) and customer impact (b)**:  
   - If both are true → **P0** (override all other conditions)
2. **Check for no workaround (c)**:  
   - If true → **P2**
3. **Check for deadline (d)**:  
   - If true → **P1**
4. **Check for executive sender (e) or urgent request (f)**:  
   - If either is true → **P1**
5. **Default**: If none of the above → **P3**

## Cautions
- Conditions must be evaluated in strict order: **a/b/c > d > e/f**.
- **P0** takes precedence over all other conditions.
- **P2** override only applies when both deadline (d) and urgent request (f) are present.
- **P1** is assigned for executive sender (e) or deadline (d) unless overridden by **P0** or **P2**.

Current observations and environment feedback always override this skill.