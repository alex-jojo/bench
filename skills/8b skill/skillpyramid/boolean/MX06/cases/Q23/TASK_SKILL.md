# Email Priority Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, or urgent requests using organizational policy.

## Possible Strategies
1. **Check for explicit deadlines (d)**: Emails with clear deadlines (e.g., "must be completed by 09:00 on November 10") trigger **P0** immediately.
2. **Evaluate service failure (a) or customer impact with no workaround (b AND c)**: If no deadline, check for service failure or blocked customer with no workaround for **P0**.
3. **Check for executive sender (e) or urgent request (f)**: If no higher conditions, executive involvement or explicit urgency (e.g., "act immediately") triggers **P1**.
4. **Default to P3**: If none of the above, assign **P3** for non-urgent, non-impactful emails.

## Retrieved Lessons
- **Deadline override**: Explicit deadlines (d) always take precedence over other conditions (mx-mx06-h14).
- **Service failure priority**: Service failure (a) or customer impact with no workaround (b AND c) warrants **P0** (priority-assignment-service-failure).
- **Urgency caution**: Avoid assuming urgency (f) without explicit wording (service-failure-p0).

## Execution Checklist
- **Check for deadline (d)**: Does the email state a specific completion date/time?  
  - Yes → Assign **P0** immediately.  
  - No → Proceed to next condition.  
- **Check for service failure (a) or (b AND c)**:  
  - Service failure confirmed? → **P0**.  
  - Customer blocked and no workaround? → **P0**.  
- **Check for executive sender (e) or urgent request (f)**:  
  - Executive sender? → **P1**.  
  - Explicit urgent request? → **P1**.  
- **Default**: If no conditions met, assign **P3**.

## Cautions
- **Deadline priority**: Always evaluate deadlines first, even if other conditions (e.g., service failure) are present.  
- **Avoid assumptions**: Do not infer urgency (f) from vague language like "urgent" without explicit requests.  
- **Explicit requirements**: Ensure deadlines (d) are explicitly stated (e.g., "must be completed by 09:00") to trigger **P0**.

Current observations and environment feedback always override this skill.