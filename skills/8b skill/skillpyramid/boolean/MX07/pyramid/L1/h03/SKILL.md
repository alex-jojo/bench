---
name: mx-mx07-h03
description: |
  Skill that detects explicit urgent requests and applies P0 priority when triggered
---

### Skill:  
[reuse skill: detect-explicit-urgent-request | when: fact f is true | provides: P0 trigger]  
If the detect-explicit-urgent-request skill returns true, assign priority P0. Otherwise, evaluate other conditions in order:  
1. Service failure (a) → P0  
2. Customer impact (b) and no workaround (c) → P0  
3. Deadline (d) → P1  
4. Executive sender (e) → P1  
5. Default → P3  

### Observations:  
- **Fact f** is true ("This is urgent. Please act immediately..."), triggering the reuse of detect-explicit-urgent-request.  
- The specialized skill confirms P0, overriding other conditions.  
- **Facts a, b, c, d, e** are false, so the default (P3) would apply if **f** were not true, but **f** overrides this.  

### Unresolved Alternatives:  
- Could **fact e** (executive sender) independently trigger **P0** without **f**? The example does not provide evidence for this.  
- Could **fact d** (deadline) also trigger **P0**? The example lacks a deadline, so this remains untested.  

### Guidance:  
Delegate explicit urgent request detection to the specialized skill. If triggered, assign P0. Otherwise, follow standard priority logic.
