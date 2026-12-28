# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition determines the priority. If none of a-c are true, the default is determined by d-e-f.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) takes precedence over other factors. If a is true, priority is P0.
- **MX-mx06-h10**: Explicit urgent request (f) and deadline (d) override service failure (a) when both are true.
- **MX-mx06-h12**: Service failure (a) is the first true condition and dictates P0, overriding deadlines (d).
- **MX-mx06-h06**: Executive sender (e) and urgent request (f) can influence priority but are secondary to service failure (a).

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - **True**: Assign P0.  
   - **False**: Proceed to check b (customer impact).  

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - **True**: Assign P1.  
   - **False**: Proceed to check c (no workaround).  

3. **Check for no workaround (c)**: Is there no available workaround?  
   - **True**: Assign P2.  
   - **False**: Proceed to check d (deadline).  

4. **Check for deadline (d)**: Does the email state a deadline?  
   - **True**: Assign P2.  
   - **False**: Proceed to check e (executive sender).  

5. **Check for executive sender (e)**: Is the sender an executive?  
   - **True**: Assign P2.  
   - **False**: Proceed to check f (urgent request).  

6. **Check for urgent request (f)**: Does the sender explicitly ask for immediate action?  
   - **True**: Assign P0.  
   - **False**: Assign P3 (default).  

## Cautions
- Conditions must be evaluated in strict order.  
- Default logic (P3) applies only when a-c are all false.  
- The presence of multiple true conditions (e.g., a and f) does not override the first true condition in the ordered checks.  
- The email's content must be analyzed for explicit statements about service failure, customer impact, deadlines, and urgency.  
- Executive sender (e) and urgent request (f) are secondary factors but do not override the first true condition (a-c).