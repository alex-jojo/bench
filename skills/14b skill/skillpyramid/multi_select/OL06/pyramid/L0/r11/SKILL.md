---
name: multi-select-ol06-r11
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Section `d` (Handover Details)** is included when `handover_method` and `handover_date` are provided in the reference, regardless of flags. Observed in R11 with reward=1.
- **Section `e` (Relocation Info)** is included when `cross_city_move` is true, even if `support_requested` is false. Observed in R11 with reward=1.
- **Section `a` (Position/Start Date)** is required for all onboarding letters. Observed in R11, but **duplicate entries** (second write_section call) earned 0 reward, confirming that **only one instance** of each section is allowed.

**Excluded Possibilities:**
- **Section `c` (Company Equipment)** is not included in R11 despite `company_equipment`=true. This suggests it may be conditionally required, but the evidence does not confirm its inclusion rules. The failure in R11 may stem from missing sections like `c` or `f` (training details).
- **Section `b` (Contact Info)** is included in R11, but no flag explicitly triggers it. Its inclusion may be mandatory by policy, though this is unresolved.

**Unresolved Alternatives:**
- The failure in R11 (task_success=false) may be due to **missing required sections** (e.g., `c` for equipment or `f` for training) or **incorrect field values** in existing sections. The draft included `a`, `b`, `d`, `e`, but the reference also contains `training_session`, `access_slot`, and `benefit_name`, which may map to other sections not written.
- Whether `normally_remote`=false excludes remote-work-specific sections is unresolved, as no such sections were tested in R11.

**Citations:**
- R11: Sections `a`, `b`, `d`, `e` were written but task failed, indicating incomplete coverage of required sections.
- R11: Duplicate `a` earned 0 reward, confirming strict one-time inclusion per section.
