# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate conditions in order: a (service failure), (b AND c) OR d (customer impact + workaround or deadline), e OR f (executive sender or urgent request). The first true condition determines the priority. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx03-h16**: Service failure (a) + urgent request (f) → P0.
- **MX-mx03-h19**: Deadline (d) + executive sender (e) → P0.
- **MX-mx03-h14**: No workaround (c) → P2.
- **MX-mx03-h09**: Service failure (a) + unaffected customer (b false) → P2.
- **MX-mx03-h02**: Service failure (a) + customer impact (b) + no workaround (c) + urgent request (f) → P0 (but feedback rules out P0).

## Execution Checklist
1. **Check for service failure (a)**: "Internal processing service has failed" → **True**.
2. **Check (b AND c) OR d**: 
   - b (customer impact): "Customer's work is blocked" → **True**.
   - c (no workaround): "Workaround is available" → **False**.
   - d (deadline): "Delivery must be completed by 09:00 on November 10" → **True**.
   - Since d is true, this condition is **True**.
3. **Check e OR f**: 
   - e (executive sender): "Chief Operating Officer" → **True**.
   - f (urgent request): "This is urgent. Please act immediately" → **True**.
4. **Apply priority rules**:
   - a is true → **P0**.
   - If a is false, check (b AND c) OR d. Here, d is true → **P0**.
   - If a and d are false, check e OR f. Here, e and f are true → **P0**.
   - If all false, default to **P3**.

## Cautions
- Conditions must be evaluated in strict order. Overlooking a condition may lead to incorrect priority.
- If a deadline (d) and service failure (a) are both true, a takes precedence (P0).
- If the sender is an executive (e) but a is false, check d or f for priority.
- Feedback overrides the framework; adjust based on environment responses.