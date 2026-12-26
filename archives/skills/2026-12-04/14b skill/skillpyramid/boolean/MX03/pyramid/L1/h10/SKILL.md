---
name: MX-mx03-h10
description: |
  Skill for Future Cases with Executive Urgency Check
---

### Skill for Future Cases with Executive Urgency Check

**Observation:**  
When an email from an executive (e) mentions no workaround is available (c), but does **not** include a deadline (d) or urgent request (f), and the service is operational (¬a) with no business impact (¬b), the correct priority is **P3**, not P2. However, if the sender is an executive (e) and explicitly requests urgent action (f), prioritize as **P0** immediately using the shared executive urgency rule.

**Supporting Trajectory:**  
- **H10** (incorrectly labeled P2): The email includes c (no workaround) and e (executive), but lacks d (deadline) and f (urgent request). The correct label is **P3** (default), as none of the three ordered conditions (likely involving a, b, or d/f) are met.  
- **New Rule**: If e and f are both true, use the [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority] to assign P0 immediately, overriding other conditions.

**Unresolved Alternatives:**  
- The exact structure of the three ordered conditions remains unclear, but this case confirms that c + e **alone** do not justify P2 without additional urgency indicators (d or f).  
- Future cases with c + e + d/f may require higher priority (P1 or P0), but this requires testing.  

**Guidance:**  
- If c (no workaround) and e (executive) are true, but d (deadline) and f (urgent request) are false, **default to P3** unless other conditions (e.g., a or b) are also true.  
- **Check for e and f first**: If both are true, use the [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority] to assign P0 immediately.
```

```text
[reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority]
