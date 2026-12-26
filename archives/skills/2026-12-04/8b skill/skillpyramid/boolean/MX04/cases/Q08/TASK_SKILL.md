# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, urgency, and other factors as defined by organizational policy.

## Possible Strategies
1. Check if the email reports a service failure (a) and customer impact (b) with no workaround (c) → P0
2. Identify explicit urgent requests (f) → P0
3. Detect stated deadlines (d) → P2
4. Default to P3 if no urgent conditions are met

## Retrieved Lessons
- **MX-mx04-h02**: When a service failure (a), customer impact (b), and no workaround (c) are all true → P0
- **MX-mx04-h07**: Explicit urgent requests (f) directly trigger P0
- **MX-mx04-h11**: Stated deadlines (d) map to P2
- **MX-mx04-h04**: Default priority (P3) applies if all conditions (a-f) are false

## Execution Checklist
1. **Check service failure (a)**: "Internal processing service is running normally" → **False**
2. **Check customer impact (b)**: "Customer has confirmed their work is blocked" → **True**
3. **Check workaround availability (c)**: "Workaround is available" → **False**
4. **Check for deadline (d)**: "No delivery date or deadline" → **False**
5. **Check sender role (e)**: "Project Specialist" → **False**
6. **Check urgent request (f)**: "Follow usual schedule" → **False**

## Cautions
- **Ambiguity in condition order**: Ensure conditions are evaluated in the correct sequence (a → b → c → d → e → f)
- **Deadline override**: If a deadline (d) is present, it may override other conditions
- **Executive sender (e)**: Not applicable in this case

Current observations and environment feedback always override this skill.