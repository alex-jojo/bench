---
name: multi-select-ol10-r05
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**
- **Appointment (a)** is always required, as it was added first and rewarded.
- **Training schedule (c)** is required when `normally_remote` is true. The employee is normally remote (`normally_remote = true`), so `c` was included.
- **Referral award (x)** is required when `support_requested` is true. The employee requested relocation support (`support_requested = true`), so `x` was included.
- **Equipment handover (d)** is required when `normally_remote` is true. Despite `company_equipment = false`, `d` was added and accepted, suggesting this rule applies independently of equipment issuance.

**Exclusions:**
- **Relocation support (e)** is **not required** in this case, as `cross_city_move = false` (employee stays in the same city). The evidence rules out `e` here, even though `support_requested = true`.

**Unresolved Alternatives:**
- It is unclear whether `d` (Equipment handover) is tied to `company_equipment` or `normally_remote`. The trajectory shows `d` was included when `normally_remote = true`, but this may not be a universal rule.
- The policy does not confirm whether `e` (Relocation support) is ever required when `support_requested = true` but `cross_city_move = false`. This remains untested in this instance.

**Citations:**
- Trajectory IDs: `R05`
- Observations: `add_section(a)`, `add_section(c)`, `add_section(d)`, `add_section(x)` were rewarded, and submission succeeded with these sections. `e` was not added, and `d` was accepted despite `company_equipment = false`.
