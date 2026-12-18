---
name: multi-select-ol08-r10
description: |
  **Skill: Onboarding Section Selection Based on Employee Attributes**
---

**Skill: Onboarding Section Selection Based on Employee Attributes**

**Supported Rules:**
- **Section d ("Equipment handover")** is required when `company_equipment` is true (confirmed by the trajectory's reward for adding it).
- **Section e ("Relocation support")** is required when `support_requested` is true (confirmed by the trajectory's reward for adding it).

**Unresolved Alternatives:**
- **Section a ("Appointment")** was included but no explicit policy link exists between `cross_city_move`, `support_requested`, or other facts and this section. Its inclusion may depend on untested policies (e.g., standard onboarding procedures).
- **Section x ("Referral award")** and **Section y ("Anniversary benefit")** were added but lack direct ties to the given facts. Their inclusion may stem from untested policies (e.g., default benefits for new hires) or contextual assumptions not specified in the reference material.

**Evidence:**
- The trajectory rewards sections d and e for matching `company_equipment` and `support_requested`. 
- Sections a, x, y are included but their applicability depends on policies not explicitly tied to the observed facts, leaving alternative explanations unresolved. 

**Conclusion:**  
The trajectory confirms that sections d and e are required under the given conditions. Other sections (a, x, y) may apply under untested policies, but their inclusion cannot be definitively linked to the provided facts.
