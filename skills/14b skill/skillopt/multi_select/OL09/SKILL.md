

**Required Sections**
- `add_section('a')` is always required (Appointment).
- `add_section('d')` is required if `company_equipment == true` (Equipment handover).
- `add_section('e')` is required if `support_requested == true` (Relocation support).
- `add_section('f')` is required if `normally_remote == true` (Remote access).
- `add_section('c')` is required if `cohort_training == true` (Training schedule).
- `add_section('b')` is required if `cross_city_move == true` (Onboarding contact).

**Excluded Sections**
- `x` (Referral award) and `y` (Anniversary benefit) are never required (gave 0 reward and caused rejections in failure trajectories).

**Policy Dependencies**
| Section | Fact Condition              |
|---------|-----------------------------|
| `d`     | `company_equipment == true` |
| `e`     | `support_requested == true` |
| `f`     | `normally_remote == true`   |
| `c`     | `cohort_training == true`   |
| `b`     | `cross_city_move == true`   |

**Constraints**
- Only add sections that match policy conditions (e.g., `x`/`y` are invalid).
- Duplicates (e.g., adding `e` when `support_requested == false`) cause rejections.
- All required sections must be added exactly once for task success.
