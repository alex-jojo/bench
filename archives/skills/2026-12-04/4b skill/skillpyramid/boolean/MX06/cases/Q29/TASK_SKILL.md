# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (workaround availability), d (deadline), e (sender is executive), and f (urgent request). The first true condition determines the priority. If none are true, use the default priority.

## Retrieved Lessons
- **MX-mx06-h15**: If customer impact (b) and no workaround (c) are true, priority is P1.
- **MX-mx06-h12**: Service failure (a) overrides other conditions, setting priority to P0.
- **MX-mx06-h06**: Executive sender (e) and non-urgent request (f) influence priority when service failure (a) is true.
- **MX-mx06-h20**: Service failure (a) with no customer impact (b) and no workaround (c) results in P1.
- **MX-mx06-h16**: Service failure (a) with deadline (d) and executive sender (e) sets priority to P1 if no urgent request (f) is made.

## Execution Checklist
1. **Check Condition a**: Is the email reporting a service failure?  
   - **False** (Service is confirmed running normally).  
2. **Check Condition b**: Is the customer's business affected?  
   - **False** (Customer's work is proceeding normally).  
3. **Check Condition c**: Is no workaround available?  
   - **False** (A workaround is available).  
4. **Check Condition d**: Is a deadline stated?  
   - **False** (No delivery date or deadline mentioned).  
5. **Check Condition e**: Is the sender an executive?  
   - **False** (Sender is a Project Specialist).  
6. **Check Condition f**: Does the sender explicitly ask for urgent action?  
   - **False** (Request to follow usual schedule).  

**All conditions are false**, so the default priority is **P3**.

## Cautions
- Conditions must be evaluated in order (a → b → c → d → e → f).  
- Default priority (P3) applies only when no conditions are met.  
- Ensure the email's content is fully analyzed for all six facts (a-f) before applying the default.  
- Environmental feedback always overrides the skill's recommendations.