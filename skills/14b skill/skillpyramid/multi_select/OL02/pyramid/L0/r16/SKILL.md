---
name: multi-select-ol02-r16
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Applicability:**

1. **Appointment (a)** is always required for new employees, as evidenced by its inclusion in the successful trajectory (rewarded in step 1). This aligns with the initial request specifying a start date, which necessitates scheduling.

2. **Onboarding contact (b)** is universally required for all new hires, as it was added and rewarded in step 2. No specific fact conditions were tested for this section in the example.

3. **Equipment handover (d)** was added despite `company_equipment` being false. This suggests that the policy may require equipment handover regardless of equipment issuance (possibly for documentation or procedural reasons). However, this contradicts the policy's emphasis on fact-based dependencies, leaving it as an unresolved alternative.

4. **Referral award (x)** was added when `support_requested` was true. This implies a potential rule linking `support_requested = true` to including `x`, though this connection is not explicitly stated in the policy and remains untested in other scenarios.

5. **Anniversary benefit (y)** was included despite the employee being new. This may indicate a default inclusion for all new hires, but the policy does not clarify this, making it an untested possibility.

**Unresolved Cases:**
- The inclusion of **d** (Equipment handover) when `company_equipment = false` lacks clear policy justification. The evidence neither confirms nor rules out a dependency on other facts (e.g., `normally_remote` or `cross_city_move`).
- **Relocation support (e)** was not added despite `support_requested = true`, contradicting expectations. This may reflect a policy nuance (e.g., `e` is optional unless `cross_city_move = true`), but the evidence does not confirm this.

**Conclusion:**  
Add **a, b, d, x, y** when an employee starts, as observed in the successful trajectory. However, verify dependencies for **d** and **e** in future cases, as their inclusion/exclusion in this instance does not align with explicit fact-based rules.
