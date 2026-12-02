# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, urgency, and organizational policy.

## Possible Strategies
Evaluate three ordered conditions:
1. **Service Failure (a)**: If true → P0
2. **Customer Impact (b)**: If true → P1
3. **No Workaround (c)**: If true → P2
Default to P3 if all conditions are false.

## Retrieved Lessons
- **MX-mx10-h03**: Critical issues with blocked customers and urgent requests trigger P0.
- **MX-mx10-h06**: Service failures (a) directly map to P0.
- **MX-mx10-h09**: Deadlines (d) and executive senders (e) influence priority but do not override service failures.
- **MX-mx10-h04**: Service failures (a) always trigger P0 regardless of other factors.

## Execution Checklist
1. **Check for service failure (a)**: 
   - "internal processing service has failed" → **True**
2. **Check for customer impact (b)**: 
   - "customer's work is blocked" → **True**
3. **Check for no workaround (c)**: 
   - "no workaround available" → **True**
4. **Check for deadline (d)**: 
   - No deadline mentioned → **False**
5. **Check for executive sender (e)**: 
   - "Chief Operating Officer" → **True**
6. **Check for urgent request (f)**: 
   - "This is urgent. Please act immediately" → **True**

**Priority Logic**: 
- Condition **a** (service failure) is true → **P0** (highest priority)
- Conditions **b** and **c** are also true but do not override **a** per policy.

## Cautions
- Always prioritize **a** (service failure) over other conditions.
- Ensure **a** is explicitly confirmed in the email body.
- Executive sender (**e**) and urgent request (**f**) are secondary factors.
- Default to **P3** only if **a**, **b**, and **c** are all false.

Current observations and environment feedback always override this skill.