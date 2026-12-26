

### Skill: Onboarding Letter Section Inclusion Based on Employee Flags

**Rules and Applicability:**

1. **Sections a and b are always included**:
   - **a**: `position`, `start_date` (always required).
   - **b**: `contact_name`, `contact_email` (always required).

2. **Section c (training details)**:
   - **Included if** `cohort_training` is `true`.
   - **Excluded if** `cohort_training` is `false`.

3. **Section d (handover details)**:
   - **Included if** `cross_city_move` is `false`.
   - **Excluded if** `cross_city_move` is `true`.

4. **Section e (relocation details)**:
   - **Included if** `cross_city_move` is `true`.
   - **Excluded if** `cross_city_move` is `false`.

5. **Section f (access slot)**:
   - **Included if** `normally_remote` is `true`.
   - **Excluded if** `normally_remote` is `false`.

**Unresolved Cases:**
- **Section d**: Conflicting evidence in R01 (cross_city_move `true`, d excluded) and R07 (cross_city_move `true`, d included). Further data is needed to resolve this ambiguity.
- **Section e**: In R04 (cross_city_move `false`, e included), the rule based on `cross_city_move` is contradicted. The inclusion of `relocation_contact` in the reference may override the flag-based logic.

**Examples from Trajectories:**
- **R01**: `cross_city_move` `true` → e and f included.
- **R04**: `cross_city_move` `false` → c, d, e included.
- **R07**: `cross_city_move` `true` → c, d, e included.
- **R15**: `normally_remote` `true` → f included.

**Conclusion:**  
The skill is based on flag-based rules for sections a, b, c, d, e, and f. However, exceptions exist (e.g., R01 and R04 for section d), requiring further validation. The policy should prioritize flag-based logic, with exceptions handled by additional checks (e.g., presence of `relocation_contact`).