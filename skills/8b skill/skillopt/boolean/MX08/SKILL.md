

Ordered decisions:
1. If (e AND f) → P0 (executive urgent request)
2. Else if (a AND d) → P1 (service failure with deadline)
3. Else if (b OR c) → P2 (customer impact or no workaround)
4. Else P3 (default)

Dependencies:
- e: Sender is executive
- f: Urgent request
- a: Service failure
- d: Deadline
- b: Customer impact
- c: No workaround

State transitions:
- Evaluate (e AND f) first
- Then (a AND d)
- Then (b OR c)
- Default to P3 if all conditions false
