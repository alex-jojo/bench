

### Reusable Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**
1. **Always include sections `a` and `b`:**
   - Section `a` (Position & Start Date) is always required.
   - Section `b` (Contact Name & Email) is always required.

2. **Include section `c` (Training Session & Date) if `cohort_training` is true.**
   - Example: R02, R04, R09 (successful cases with `cohort_training: true`).

3. **Include section `d` (Handover Method & Date) if `cross_city_move` is true.**
   - Example: R01, R03, R07 (successful cases with `cross_city_move: true`).

4. **Include section `e` (Relocation Contact & Deadline) if both `cross_city_move` and `support_requested` are true.**
   - Example: R03, R09 (successful cases with `cross_city_move: true` and `support_requested: true`).

5. **Include section `f` (Access Slot) if `normally_remote` is true.**
   - Example: R01, R04, R08 (successful cases with `normally_remote: true`).

6. **Include section `y` (Benefit Name) if the benefit name is "book voucher".**
   - Example: R01, R05, R09 (successful cases with `benefit_name: "book voucher"`).

**Unresolved Alternatives:**
- **Section `c` inclusion inconsistency:** In R02 (`cohort_training: true`), section `c` was omitted, conflicting with other cases. This may depend on additional flags (e.g., `normally_remote`) or a policy exception.
- **Section `e` exclusion in R03:** Despite `support_requested: true`, section `e` was not included. This may require a secondary condition (e.g., `cross_city_move: true`).

**Citations:**
- R02, R04, R09: Section `c` included when `cohort_training: true`.
- R01, R03, R07: Section `d` included when `cross_city_move: true`.
- R03, R09: Section `e` included when `cross_city_move: true` and `support_requested: true`.
- R01, R04, R08: Section `f` included when `normally_remote: true`.
- R01, R05, R09: Section `y` included for "book voucher" benefit.