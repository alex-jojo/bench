---
name: MX-mx05-h20
description: |
  **Skill Induction for Instance H20**
---

**Skill Induction for Instance H20**  
**Observations**:  
- **Condition 1**: (a AND b) OR c is **true** (service failure reported, customer's work blocked, no workaround).  
- **Condition 2**: d is **false** (no deadline stated).  
- **Condition 3**: e OR f is **true** (sender is an executive, explicit urgent request).  

**Mapping to Priority**:  
The first true condition (Condition 1) triggers the highest priority (P0). However, the submitted label **P2** was marked as incorrect, indicating the correct priority is **not P2**. The email meets **multiple high-priority criteria** (service failure, business impact, no workaround, executive sender, urgent request), which strongly suggest **P0** is the correct label.  

**Unresolved Alternative**:  
The feedback does not confirm the correct label, so the actual priority could still be **P0** or **P1** (if Condition 2 were prioritized). However, the presence of **Condition 1** (a critical service failure with business impact) overrides lower-priority conditions.  

**Instance-Specific Guidance**:  
Prioritize **P0** when **(a AND b) OR c** is true, even if other conditions (e.g., e/f) are also met. The urgency of service failure and business impact outweighs deadlines or executive requests unless explicitly stated.  

**Skill**:  
If (a AND b) OR c is true, the priority is **P0**. This applies when service failure and business impact are confirmed, regardless of other factors.
