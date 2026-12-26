# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, urgency, and sender authority according to organizational policies.

## Possible Strategies
1. Check if sender explicitly requests urgent/immediate action (f)
2. Verify if sender is executive (e)
3. Determine service failure (a)
4. Assess business impact (b)
5. Identify stated deadline (d)
6. Default to P3 if all conditions false

## Retrieved Lessons
- **Executive urgency**: Emails from executives (e) with urgent requests (f) trigger P0 (MX-mx10-h03)
- **Urgency override**: Explicit urgent requests (f) take precedence over other factors (MX-mx10-h20)
- **Service normality**: Normal service (¬a) with urgent request (f) still requires P0 (MX-mx10-h20)
- **Deadline hierarchy**: Deadlines (d) with executive sender (e) require P0 (MX-mx10-h09)
- **Workaround impact**: Absence of workaround (c) elevates priority but is secondary to urgency (MX-mx10-h03)

## Execution Checklist
- **Check urgent request (f)**: "This is urgent. Please act immediately" → **True**
- **Check executive sender (e)**: "Chief Operating Officer" → **True**
- **Check service failure (a)**: "internal processing service is running normally" → **False**
- **Check business impact (b)**: "customer's work is blocked" → **True**
- **Check deadline (d)**: "no delivery date or completion deadline" → **False**
- **Default to P3**: All conditions false → **False**

## Cautions
- Prioritize **f (urgent request)** over other conditions
- Executive sender (e) and business impact (b) are secondary factors
- Verify explicit urgent language (f) before assuming urgency
- Service normality (¬a) does not override urgent requests (f)

Current observations and environment feedback always override this skill.