# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, urgent requests, and sender role using a structured condition hierarchy.

## Possible Strategies
1. **Check for explicit urgency (f)**: If the email contains "urgent request" or similar phrasing, assign **P0**.
2. **Check for stated deadlines (d)**: If a deadline is explicitly mentioned and no urgency is present, assign **P0**.
3. **Check for no workaround (c)**: If no workaround exists and previous conditions are false, assign **P0**.
4. **Check for executive sender (e)**: If the sender is an executive and previous conditions are false, assign **P1**.
5. **Check for customer impact (b)**: If the customer's business is affected and previous conditions are false, assign **P1**.
6. **Check for service failure (a)**: If a service failure is reported and previous conditions are false, assign **P2**.
7. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Retrieved Lessons
- **Urgency (f)** always overrides all other conditions.
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent.
- **Executive status (e)** only applies when higher-priority conditions are false.
- **Customer impact (b)** and **service failures (a)** are tertiary considerations.
- **P3** is the default only when no conditions are met.

## Execution Checklist
1. **Check for explicit urgency (f)**:  
   - Look for phrases like "urgent request" or "act immediately."  
   - **If true → P0**.

2. **Check for stated deadlines (d)**:  
   - Identify explicit timeframes (e.g., "by 09:00 on November 10").  
   - **If true → P0** (only if f is false).

3. **Check for no workaround (c)**:  
   - Confirm the email states "no alternative solutions" or similar.  
   - **If true → P0** (only if f and d are false).

4. **Check for executive sender (e)**:  
   - Verify the sender's role (e.g., "Chief Operating Officer").  
   - **If true → P1** (only if f, d, and c are false).

5. **Check for customer impact (b)**:  
   - Confirm the customer's work is blocked or business is disrupted.  
   - **If true → P1** (only if f, d, c, and e are false).

6. **Check for service failure (a)**:  
   - Identify system outages or service disruptions.  
   - **If true → P2** (only if f, d, c, e, and b are false).

7. **Default to P3**:  
   - **If all conditions are false → P3**.

## Cautions
- **Urgency (f)** always overrides deadlines (d), no workaround (c), and other conditions.
- Ensure deadlines (d) are explicit timeframes, not relative terms (e.g., "soon").
- Distinguish between service failure (a) and customer impact (b) conditions.
- Avoid assigning **P0** for non-urgent emails unless f, d, or c is explicitly stated.

Current observations and environment feedback always override this skill.