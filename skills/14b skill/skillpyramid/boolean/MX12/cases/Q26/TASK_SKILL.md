# Email Priority Hierarchy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured evaluation of service failure, customer impact, workaround availability, and urgency requests, following a strict hierarchical condition order.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for service failure (a) → P0 if true
2. Check for customer impact + no workaround (b AND c) → P1 if true
3. Check for explicit urgency request (f) → P2 if true
Default to P3 if none apply.

## Retrieved Lessons
- **email-priority-hierarchy-abstract-framework**: Structured hierarchical evaluation of email urgency factors
- **email-priority-determination-via-condition-hierarchy**: Sequential condition checking for priority assignment
- **email-priority-hierarchy-abstract-pattern**: First-true condition prioritization logic
- **MX-mx12-h02**: Deadlines alone (d) without service/customer impact (a/b) do not justify P2
- **MX-mx12-h14**: (d AND e) without service failure (a) does not guarantee P0
- **MX-mx12-h05**: Deadlines (d) and executive senders (e) without urgency request (f) default to P3

## Execution Checklist
1. **Check condition a**: Is the email reporting a service failure?  
   - If true → Assign P0
2. **Check condition b AND c**: Is the customer's business affected AND no workaround available?  
   - If true → Assign P1
3. **Check condition f**: Does the sender explicitly request urgent action?  
   - If true → Assign P2
4. **Default**: If none of the above conditions are met → Assign P3

## Cautions
- **Do not assume P0 from urgency request (f) alone** without confirming higher-priority conditions (a or b+c) are false.
- **Deadlines (d) and executive senders (e)** require additional urgency triggers (a, b, or f) to elevate priority.
- **Workaround availability (c)** suppresses urgency even with deadlines or executive involvement.
- **Sender role (e)** is not explicitly evaluated in this framework unless combined with other conditions.
- **Current observation must override** if environment feedback indicates different policy rules.

Current observations and environment feedback always override this skill.