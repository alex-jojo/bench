---
name: MX-mx03-h15
description: |
  Provisional Skill for Future Cases with Executive Urgency Check
---

### Provisional Skill for Future Cases with Executive Urgency Check

**Observation:**  
When a service failure (a) and customer business impact (b) are present, but a workaround exists (¬c), a deadline is stated (d), and the sender is not an executive (¬e) or requesting urgency (¬f), the default priority (P3) is applied. The presence of a deadline (d) alone does not override the default unless paired with urgency (f) or executive context (e). Additionally, if the sender is an executive (e) and explicitly requests urgent action (f), P0 priority is assigned immediately via reuse of the executive-urgent-action-p0 rule.

**Supporting Evidence:**  
- **H15** confirms that a deadline (d) with no urgency (¬f) or executive sender (¬e) results in P3, even with service failure (a) and business impact (b).  
- **Executive-urgent-action-p0** confirms that e and f together trigger P0 priority, overriding all other conditions.  

**Unresolved Alternatives:**  
- It is unclear whether a deadline (d) with a workaround (¬c) but no urgency (¬f) could ever trigger a higher priority (P1/P2) in other scenarios.  
- The interaction between d and other factors (e.g., customer impact severity) remains untested.  

**Instance-Specific Guidance:**  
- First check if the sender is an executive (e) and explicitly requests urgency (f). If true, [reuse skill: executive-urgent-action-p0 | when: e and f | provides: P0 priority].  
- Otherwise, if a and b are present, c is false, d is present, and ¬e or ¬f, assign P3.  
- Confirm e and f are both true to trigger the reuse reference.  

**Workflow:**  
1. Check if the sender is an executive (e) and explicitly requests urgent action (f).  
2. If both e and f are true, [reuse skill: executive-urgent-action-p0 | when: e and f | provides: P0 priority].  
3. Otherwise, check if service failure (a) and business impact (b) are present.  
4. Check if a workaround exists (¬c).  
5. Check if a deadline (d) is stated.  
6. Confirm the sender is not an executive (¬e) or not requesting urgency (¬f).  
7. Assign P3 priority.  

**Verification:**  
- Confirm e and f are both true to trigger the reuse reference.  
- Validate that the priority is set to P3 only when e and/or f are false.  

**Constraints / Guardrails:**  
- This rule takes precedence over all other conditions when e and f are true.  
- Does not apply if either e or f is false.  

**Output:**  
P3 priority assigned (or P0 via reuse if e and f are true).
