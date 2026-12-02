# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority as P0-P3 based on service failure, customer impact, deadlines, executive senders, and urgent requests using organizational policy.

## Possible Strategies
1. Check for service failure (a) - highest priority (P0)
2. If no service failure, check for customer impact (b) and no workaround (c) - P1
3. If no service failure or customer impact, check for deadline (d), executive (e), or urgent request (f) - P2
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- Service failures (a) always override other conditions for P0
- Customer impact (b) combined with no workaround (c) warrants P1
- Deadlines (d), executives (e), or urgent requests (f) require P2
- Default to P3 when no conditions are met

## Execution Checklist
- Check if service failure (a) is reported: "internal processing service has failed and has not yet recovered" → **True**
- Verify customer business impact (b): "customer has confirmed that their work is proceeding normally" → **False**
- Confirm workaround availability (c): "verified that a workaround is available" → **False**
- Check for deadline (d): "We have not agreed on a delivery date" → **False**
- Identify sender role (e): "Project Specialist" → **False**
- Detect urgent request (f): "Please follow up on the usual schedule" → **False**

## Cautions
- Service failure (a) takes precedence over all other conditions
- Ensure no conflicting conditions override the priority hierarchy
- Default to P3 only when all conditions are explicitly false

Current observations and environment feedback always override this skill.