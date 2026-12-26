# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making to identify required onboarding sections based on employee attributes and company policy.

## Possible Strategies
- Use employee facts (cross_city_move, support_requested, etc.) to determine required sections.
- Prioritize sections explicitly tied to facts (e.g., support_requested → relocation support).
- Consider sections that are universally required (e.g., Appointment) based on trajectory evidence.

## Retrieved Lessons
- **multi-select-ol07-r02**: Section e (Relocation support) is required when support_requested is true; section d (Equipment handover) is required when company_equipment is true.
- **multi-select-ol07-r06**: Section a (Appointment) is required when support_requested and cross_city_move are both true; section d is required regardless of company_equipment.
- **multi-select-ol07-r08**: Section a is always required; sections x and y may be universally required.
- **multi-select-ol07-r14**: Sections a, b, d, and y are required even when facts do not directly align.
- **multi-select-ol07-r05**: Sections a and b are always required; sections c and f are not needed when cohort_training and normally_remote are false.

## Execution Checklist
1. **Check cross_city_move** (true): 
   - Add **a (Appointment)** if universally required (e.g., r05, r08).
   - Add **b (Onboarding contact)** if universally required (r05).
   - Do not add **e (Relocation support)** unless support_requested is true (false here).

2. **Check company_equipment** (false): 
   - Do not add **d (Equipment handover)** unless policy requires it unconditionally (r14 suggests this, but r02 contradicts).

3. **Check support_requested** (false): 
   - Do not add **e (Relocation support)**.

4. **Check normally_remote** (false): 
   - Do not add **f (Remote access)**.

5. **Check cohort_training** (false): 
   - Do not add **c (Training schedule)**.

6. **Consider universal requirements**: 
   - Add **a (Appointment)** and **b (Onboarding contact)** based on r05 and r08.
   - Avoid adding **x (Referral award)** and **y (Anniversary benefit)** unless explicitly required by policy (unclear here).

## Cautions
- Do not assume section requirements based solely on name matching (e.g., "relocation support" ≠ `support_requested`).
- Avoid adding sections not directly tied to facts (e.g., x, y) unless policy confirms.
- Verify policy rules for sections like **d (Equipment handover)** when company_equipment is false (r14 vs. r02 conflict).
- Ensure no duplicates and submit only when all required IDs are included.

Current observations and environment feedback always override this skill.