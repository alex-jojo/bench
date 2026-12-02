# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer affected), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition determines the priority; otherwise, use the default.

## Retrieved Lessons
- **MX-mx09-h10**: If no workaround is available (c), prioritize P2.
- **MX-mx09-h14**: If service failure (a) is reported, prioritize P0.
- **MX-mx09-h17**: If deadline (d) and urgent request (f) are present, use default (P2).
- **MX-mx09-h03**: If none of a, b, c are true, use default (P2).
- **MX-mx09-h16**: If customer's business is affected (b) but no other conditions are true, use default (P3).

## Execution Checklist
1. **Check for service failure (a)**: Is the internal service running normally?  
   - **False** (service is running normally).

2. **Check for customer impact (b)**: Is the customer's work blocked?  
   - **True** (customer's work is blocked).

3. **Check for no workaround (c)**: Is there currently no workaround available?  
   - **True** (no workaround is available).

4. **Check for deadline (d)**: Is there a stated deadline?  
   - **True** (delivery must be completed by 09:00 on November 10).

5. **Check for executive sender (e)**: Is the sender an executive?  
   - **False** (sender is a Project Specialist).

6. **Check for urgent request (f)**: Is there an explicit request for urgent action?  
   - **True** ("This is urgent. Please act immediately...").

**Decision**: The first true condition is **b (customer's business is affected)**. However, the email also satisfies **c (no workaround)**. According to the task structure, the first true condition (b) determines the priority. However, the retrieved skill **MX-mx09-h10** explicitly states that if **c** is true, the priority is **P2**. Since **c** is true and is evaluated after **b**, the priority is determined by **c**.

## Cautions
- Ensure conditions are evaluated in order (a, b, c, d, e, f).
- Deadlines and urgency override defaults if applicable.
- If **c (no workaround)** is true, prioritize **P2** regardless of other conditions.
- The sender being an executive (e) or requesting urgent action (f) does not override the priority set by **c** in this case.