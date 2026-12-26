

# Onboarding Section Selection Skill for OL08

## Application Procedure

1. **Always add "a" (Appointment)** and **"b" (Onboarding contact)** for all new hires. These are standard mandatory sections regardless of other conditions.

2. **Add "e" (Relocation support)** if `support_requested` is **true**. Exclude it if `support_requested` is **false**.  
   - *Exception:* One trajectory (R19) excluded "e" despite `support_requested = true`, but this may be a policy exception or error.

3. **Add "d" (Equipment handover)** if `company_equipment` is **true**. Exclude it if `company_equipment` is **false**.  
   - *Unresolved:* One trajectory (R02, R04) added "d" despite `company_equipment = false`, suggesting potential policy exceptions or reward misalignment.

4. **Add "c" (Training schedule)** if `cohort_training` is **true**.  
   - *Unresolved:* Some trajectories (R09, R11) added "c" even when `cohort_training = false`, but no policy confirms this as valid.

5. **Add "f" (Remote access)** if `normally_remote` is **true**. Exclude it if `normally_remote` is **false**.

6. **Exclude "x" (Referral award)** and **"y" (Anniversary benefit)** unless explicitly tied to facts (e.g., `cross_city_move` and `support_requested` both true). These sections were incorrectly added in multiple trajectories, leading to task failure.

---

## Conditional Rules

| Section | Condition | Action |
|--------|-----------|--------|
| **a** | Always | Add |
| **b** | Always | Add |
| **e** | `support_requested = true` | Add |
| **d** | `company_equipment = true` | Add |
| **c** | `cohort_training = true` | Add |
| **f** | `normally_remote = true` | Add |
| **x, y** | No factual justification | Exclude |

---

## Unresolved Cases

- **"d" (Equipment handover)**: Trajectories R02 and R04 added "d" despite `company_equipment = false`. This may reflect a policy exception or reward misalignment.
- **"c" (Training schedule)**: Trajectories R09, R11, and R13 added "c" even when `cohort_training = false`, but no policy confirms this as valid.
- **"e" (Relocation support)**: Trajectory R19 excluded "e" despite `support_requested = true`, suggesting a possible exception or policy gap.

---

## Policy Notes

- Section names **do not imply requirements** (e.g., "e" is not automatically required for relocation, only if `support_requested` is true).
- **Task failure** in trajectories often stemmed from adding untested sections (e.g., "x," "y") or omitting required ones (e.g., "d" when `company_equipment = true`).
- **Remote access (f)** and **training schedule (c)** may depend on unstated conditions (e.g., IT setup, role-specific policies), but no evidence confirms this.

---

## Example Workflow

Given facts:  
- `support_requested = true`  
- `company_equipment = true`  
- `cohort_training = true`  
- `normally_remote = true`  

**Steps:**  
1. Add "a" (Appointment) ✅  
2. Add "b" (Onboarding contact) ✅  
3. Add "e" (Relocation support) ✅  
4. Add "d" (Equipment handover) ✅  
5. Add "c" (Training schedule) ✅  
6. Add "f" (Remote access) ✅  
7. Exclude "x" and "y" ❌  

**Submit** after all required sections are added.