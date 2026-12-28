---
name: MX-mx02-h02
description: |
  The email reports a service failure (a is true) but the customer's business is unaffected (b is false). The sender is an executive (e is true) and explicitly asks for urgent action (f is true), but the customer's business is not impacted. The three conditions are evaluated in order:
---

The email reports a service failure (a is true) but the customer's business is unaffected (b is false). The sender is an executive (e is true) and explicitly asks for urgent action (f is true), but the customer's business is not impacted. The three conditions are evaluated in order:  
1. **a AND not b** (service failure with no customer impact) → **True** (a is true, b is false).  
2. **d AND e** (deadline + executive) → **True** (d is true, e is true).  
3. **f AND e** (urgent request + executive) → **True** (f is true, e is true).  

The first true condition is **a AND not b**, which maps to **P1** (a moderate priority due to the service failure being isolated from customer impact, but with no workaround needed). The default (P3) is not triggered.  

**Skill**: If a service failure is reported but the customer's business is unaffected (a AND not b), prioritize **P1**.  
**Unresolved**: If a deadline (d) or executive (e) involvement is present, prioritize **P0** (e.g., if the deadline is critical).  
**Instance-specific guidance**: Always prioritize **P0** when a deadline is explicitly stated (d) or the sender is an executive (e) with urgent action requested (f), even if the customer is unaffected.
