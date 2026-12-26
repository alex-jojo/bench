---
name: multi-select-ol11-r15
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**
1. **Section A (Position, Start Date):** Always required. Observed in all successful attempts (trajectory R15) and aligns with the policy's "always required" category. The presence of `start_date` and `position` in the reference data ensures this section is mandatory.
2. **Section B (Contact Name, Email):** Required when a contact name is provided. The trajectory (R15) includes this section because `contact_name` is present in the reference data. This aligns with the policy's "at most two attributes" rule, as the contact name is a direct field.
3. **Section F (Access Slot):** Required when the employee has a defined start date. In R15, the `start_date` is explicitly set, and the access slot was included. This suggests a dependency on the start date, though the policy allows for alternative conditions (e.g., relocation support or training dates).

**Unresolved Alternatives:**
- **Section F's Dependency:** While the start date appears to trigger inclusion in R15, the policy allows for other conditions (e.g., `support_requested` being true). The evidence does not rule out that `support_requested` or `cross_city_move` could also influence this section's inclusion.
- **Section C/D/E (Unobserved):** The trajectory (R15) does not include sections C, D, or E. This does not confirm they are never required, as the policy allows for "never required" or conditional inclusion based on untested attributes (e.g., `company_equipment` or `normally_remote`).

**Evidence Excludes:**
- **Section F's Relocation Dependency:** The `cross_city_move` flag is false in R15, yet the section was included. This rules out a direct dependency on relocation status for Section F.

**Caveats:**
- A single example (R15) cannot establish an "always" or "never" rule. Further testing is needed to validate Section F's conditions.
