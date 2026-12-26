---
name: multi-select-ol05-r01
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules Based on Observations (R01):**

1. **Relocation Support (Section e)** is required when `support_requested` is **true**.  
   - *Evidence*: Section `e` was added and rewarded in R01, where the employee explicitly requested relocation support.

2. **Training Schedule (Section c)** is required when `cohort_training` is **true**.  
   - *Evidence*: Section `c` was added and rewarded in R01, where the employee attends cohort training.

3. **Appointment (Section a)** is required when a specific start date is provided in the request.  
   - *Evidence*: Section `a` was added and rewarded in R01, where the employee’s start date (2027-05-31) was explicitly stated.

4. **Equipment Handover (Section d)** is included regardless of `company_equipment` (even when false).  
   - *Observation*: Section `d` was added and rewarded in R01, though `company_equipment` was false. This suggests the policy may require it unconditionally or based on other factors not captured in the given facts.

5. **Remote Access (Section f)** is included when `normally_remote` is **false** (on-site work).  
   - *Observation*: Section `f` was added and rewarded in R01, where `normally_remote` was false. This contradicts intuitive expectations but aligns with the task success.

6. **Referral Award (Section x)** and **Anniversary Benefit (Section y)** are included in all cases observed.  
   - *Observation*: Sections `x` and `y` were added and rewarded in R01, but no facts directly link them to the scenario. This may indicate a policy requiring their inclusion by default or based on unobserved conditions (e.g., role-specific rules not provided in the facts).

**Unresolved Alternatives:**  
- The inclusion of sections `d`, `f`, `x`, and `y` cannot be definitively tied to the provided facts. While they were rewarded in R01, their applicability in other cases remains uncertain.  
- A single example (R01) does not establish universal rules (e.g., "always include x/y") but confirms their validity in this instance.  

**Excluded Possibilities:**  
- Sections not added in R01 (e.g., `b`, `g`, `h`, etc.) are not required here, as the task succeeded without them.  

**Conclusion:**  
Select sections `a`, `c`, `d`, `e`, `f`, `x`, and `y` when:  
- `support_requested` is true (e),  
- `cohort_training` is true (c),  
- A start date is provided (a),  
- And unconditionally include `d`, `f`, `x`, and `y` based on the observed policy.  
*Note: Alternative explanations for `d`, `f`, `x`, and `y` exist and require further validation.*
