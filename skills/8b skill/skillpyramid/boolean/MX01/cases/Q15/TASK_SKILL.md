# Priority Determination via Condition-Based Ordering

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority based on a predefined condition hierarchy that prioritizes urgency, deadlines, and critical factors over other considerations.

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
   - Look for phrases like "urgent request," "act immediately," or "please act immediately."  
   - If found, assign **P0**.  

2. **Check for stated deadlines (d)**:  
   - Identify explicit timeframes (e.g., "delivery must be completed by 09:00 on November 10").  
   - If found and urgency is absent, assign **P0**.  

3. **Check for no workaround (c)**:  
   - Verify if the email states "no alternative solutions" or "no workaround available."  
   - If found and higher conditions are false, assign **P0**.  

4. **Check for executive sender (e)**:  
   - Confirm the sender's role (e.g., "Chief Operating Officer").  
   - If found and higher conditions are false, assign **P1**.  

5. **Check for customer impact (b)**:  
   - Look for phrases like "customer work is blocked" or "business is affected."  
   - If found and higher conditions are false, assign **P1**.  

6. **Check for service failure (a)**:  
   - Identify system outage reports or service disruption mentions.  
   - If found and higher conditions are false, assign **P2**.  

7. **Default to P3**:  
   - If none of the above conditions apply, assign **P3**.

## Cautions
- **Urgency (f)** always overrides all other conditions.
- **Deadlines (d)** are only prioritized if higher urgency conditions are absent.
- **Executive status (e)** is only considered if prior conditions are false.
- **Customer impact (b)** and **service failures (a)** are tertiary considerations.
- **P3** is the default only when no conditions are met.

Current observations and environment feedback always override this skill.