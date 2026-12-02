# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email (P0, P1, P2, or P3) based on six conditions: service failure (a), customer business impact (b), no workaround (c), deadline (d), sender role (e), and urgency request (f). The first true condition determines the priority; if none are true, default to P3.

## Possible Strategies
1. **Check for service failure (a)**: If true, prioritize P0.  
2. **Check for customer business impact (b)**: If true, prioritize P1.  
3. **Check for no workaround (c)**: If true, prioritize P1.  
4. **Check for deadline (d)**: If true, prioritize P1.  
5. **Check for sender role (e)**: If true, prioritize P1.  
6. **Check for urgency request (f)**: If true, prioritize P0.  

## Retrieved Lessons
- **MX-mx03-h01**: Executive role (e) negates urgency (f) if no explicit request for urgency is made.  
- **MX-mx03-h04**: No workaround (c) leads to P1 unless overridden by a deadline (d) or urgency (f).  
- **MX-mx03-h09**: Service failure (a) and no workaround (c) with no deadline (d) leads to P2.  
- **MX-mx03-h15**: Deadline (d) overrides urgency (f) if no workaround (c) is available.  
- **MX-mx03-h02**: Multiple high-priority factors (a, b, c, f) may override default logic.  
- **MX-mx03-h18**: Deadline (d) alone warrants P1, even without a workaround (c) or urgency (f).  

## Execution Checklist
1. **Service Failure (a)**: Is the internal service reported as failing?  
   - **False** (service is confirmed normal).  
2. **Customer Impact (b)**: Is the customer's business affected?  
   - **True** (customer confirms work is blocked).  
3. **No Workaround (c)**: Is there no available workaround?  
   - **True** (email states no workaround is available).  
4. **Deadline (d)**: Is a deadline explicitly stated?  
   - **True** (delivery must be completed by 09:00 on November 10).  
5. **Sender Role (e)**: Is the sender an executive?  
   - **True** (sender is the Chief Operating Officer).  
6. **Urgency Request (f)**: Is there an explicit request for urgent action?  
   - **False** (email requests to follow the usual schedule).  

## Cautions
- Conditions are evaluated in strict order: a → b → c → d → e → f.  
- A deadline (d) alone warrants P1, even without a workaround (c) or urgency (f).  
- Executive role (e) does not independently elevate priority if urgency (f) is negated.  
- Verify that deadlines, customer impact, and executive roles are correctly identified.  
- Current observations and environment feedback always override this skill.