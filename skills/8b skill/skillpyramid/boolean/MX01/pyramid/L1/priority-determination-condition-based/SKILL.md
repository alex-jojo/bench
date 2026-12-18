---
name: priority-determination-condition-based
description: |
  Abstract skill for determining email priority using a condition-based ordering hierarchy (f > d > c > e > b > a > P3)
---

description: Determines email priority using a structured condition hierarchy where urgency (f), deadlines (d), and critical factors (c) take precedence over executive status (e), customer impact (b), and service failures (a). Default to P3 if no conditions apply.

# Priority Determination via Condition-Based Ordering

## Purpose
Assigns email priority based on a predefined condition hierarchy that prioritizes urgency, deadlines, and critical factors over other considerations.

## When to Use
- Emails requiring priority classification based on explicit urgency, deadlines, or critical system impacts
- Situations where multiple conditions may apply but need to be evaluated in a specific order
- Workflows needing standardized priority assignment across different email types

## Inputs / Expected Context
- Email content with potential indicators of urgency (f), deadlines (d), no workaround (c), executive sender (e), customer impact (b), or service failure (a)
- Historical priority assignment feedback for validation

## Workflow
1. **Check for explicit urgency (f)**: If the email contains "urgent request" or similar phrasing, assign **P0**
2. **Check for stated deadlines (d)**: If a deadline is explicitly mentioned and no urgency is present, assign **P0**
3. **Check for no workaround (c)**: If no workaround exists and previous conditions are false, assign **P0**
4. **Check for executive sender (e)**: If the sender is an executive and previous conditions are false, assign **P1**
5. **Check for customer impact (b)**: If the customer's business is affected and previous conditions are false, assign **P1**
6. **Check for service failure (a)**: If a service failure is reported and previous conditions are false, assign **P2**
7. **Default to P3**: If none of the above conditions apply, assign **P3**

## Verification
- Confirm urgency (f) through explicit phrases like "act immediately" or "urgent request"
- Validate deadlines (d) through explicit timeframes
- Identify no workaround (c) when the email states "no alternative solutions"
- Verify executive status (e) through sender role identification
- Confirm customer impact (b) through business disruption descriptions
- Check for service failures (a) through system outage reports

## Constraints / Guardrails
- **Urgency (f)** always overrides all other conditions
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent
- **Executive status (e)** only applies when higher-priority conditions are false
- **Customer impact (b)** and **service failures (a)** are tertiary considerations
- **P3** is the default only when no conditions are met

## Output
- **P0**: For emails with explicit urgency, deadlines, or no workaround
- **P1**: For executive senders or customer impact without higher-priority conditions
- **P2**: For service failures without higher-priority conditions
- **P3**: For non-urgent, non-critical emails
