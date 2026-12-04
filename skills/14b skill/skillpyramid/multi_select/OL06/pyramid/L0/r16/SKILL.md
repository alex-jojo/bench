---
name: multi-select-ol06-r16
description: |
  Provisional Skill: Section Inclusion Based on Reference Data Fields
---

### Provisional Skill: Section Inclusion Based on Reference Data Fields

**Observations from Trajectory R16:**
- The successful draft included sections **a, b, d, e, f**. These sections correspond to fields explicitly present in the `work_order.reference` (e.g., `position`, `start_date`, `contact_name`, `handover_method`, `relocation_contact`, `access_slot`).
- No sections were omitted due to flag conditions (e.g., `cross_city_move: true` or `company_equipment: true`). Instead, inclusion was determined by the **presence of required fields** in the reference data.

**Supported Rules:**
- A section is **required** if its fields are explicitly provided in the `work_order.reference`. For example:
  - Section **a** (position, start_date) was included because both fields were in the reference.
  - Section **e** (relocation_contact, relocation_deadline) was included because those fields were present, even though `support_requested: false`.

**Unresolved Alternatives:**
- The policy states sections may depend on **at most two attributes** (e.g., `cross_city_move` and `support_requested`). However, this trajectory does not test whether flag combinations (e.g., `cross_city_move: true` + `support_requested: false`) override or modify section inclusion rules. The current evidence only confirms field presence as a trigger.

**Untested Possibility:**
- Whether sections like **c** (equipment details) or **g** (benefit info) are conditionally included based on flags like `company_equipment: true` or `normally_remote: false`. These were not included in this case, but the evidence does not rule out their inclusion in other scenarios.

**Conclusion:**
- **Include sections** whose fields are explicitly listed in the `work_order.reference`. 
- **Do not assume** flag-based exclusions unless multiple trajectories confirm such dependencies.
