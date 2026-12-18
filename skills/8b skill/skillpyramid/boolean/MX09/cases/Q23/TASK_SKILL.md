# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0, P1, P2, or P3) based on service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
1. Check if the email reports a service failure (a) or is from an executive (e) → Assign **P0**
2. If not, check if the customer's business is affected (b) and no workaround exists (c) → Assign **P0**
3. If not, check for a stated deadline (d) or urgent request (f) → Assign **P1**
4. If none of the above, default to **P3**

## Retrieved Lessons
- **executive-or-service-failure-p0**: P0 is assigned for executives (e) or service failures (a)
- **mx-mx09-h02**: P0 also applies if both business impact (b) and no workaround (c) are true
- **mx-mx09-h16**: Conditions are evaluated in sequence, with P0 taking precedence over other factors

## Execution Checklist
- **Check for service failure (a)**: "internal processing service has failed" → ✅ True
- **Check for executive sender (e)**: "Project Specialist" → ❌ False
- **Check for business impact (b) and no workaround (c)**: "customer's work is blocked" and "no workaround available" → ✅ True
- **Check for deadline (d) or urgent request (f)**: "delivery must be completed by 09:00" and "act immediately" → ✅ True

## Cautions
- **Condition order matters**: Service failure (a) and business impact (b) with no workaround (c) take precedence over deadlines (d) or urgent requests (f)
- **Avoid override conflicts**: Even with multiple true conditions, the first evaluated condition determines priority
- **Default to P3**: Only applicable if all conditions (a, b, c, d, e, f) are false

Current observations and environment feedback always override this skill.