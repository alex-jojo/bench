---
name: multi-select-ol09-r03
description: |
  Provisional Skill: Section Inclusion Rules Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Observed Conditions from Trajectory R03:**
- **company_equipment** is `true` (equipment issued).
- **support_requested** is `true` (relocation support requested).
- **normally_remote** is `true` (remote work usual).
- **cross_city_move** is `false` (no relocation).
- **cohort_training** is `false` (no training attendance).

**Established Inclusions:**
- Sections **a**, **b**, **d**, and **f** were written with correct fields (rewarded steps). These likely correspond to:
  - **a**: Position and start date.
  - **b**: Contact details.
  - **d**: Handover method/date.
  - **f**: Access slot.

**Untested Possibilities:**
- Sections **c** (equipment details) and **e** (relocation support) may be required due to **company_equipment** and **support_requested** being `true`. These were **not written** in the draft, contributing to task failure.

**Evidence-Ruled-Out Cases:**
- Duplicates of section **a** (e.g., second write in step 5) do **not** earn rewards, confirming that **duplicates are invalid** and must be avoided.

**Unresolved Alternatives:**
- The policy specifies sections are required based on **at most two attributes**. It is unclear which attributes trigger sections **c** and **e** (e.g., whether **support_requested** alone mandates section **e**, or if **company_equipment** and **normally_remote** together trigger section **c**). Further evidence is needed to confirm these mappings.

**Actionable Rule:**
- Include sections **a**, **b**, **d**, and **f** for all onboarding letters. Additionally, include:
  - **Section c** if **company_equipment** is `true`.
  - **Section e** if **support_requested** is `true`.
- Avoid duplicates by writing each required section **once**. 

**Caveat:**
- A single episode cannot confirm universal rules. For example, **normally_remote** being `true` may or may not require section **g** (remote work setup), but this case does not test it.
