# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are written with correct field values and submitted exactly once.

## Possible Strategies
1. **Identify required sections** based on the five attributes and work order flags.
2. **Write sections** with correct field values from the reference data.
3. **Submit** the letter only after all required sections are included with correct values.

## Retrieved Lessons
- **Always required sections**: `a` (position/start date) and `b` (contact name/email) are consistently included regardless of attributes.
- **Conditional required sections**: 
  - `e` (relocation details) when `cross_city_move` is true and `support_requested` is true.
  - `f` (access slot/referral code) when `normally_remote` is false.
- **Excluded sections**: `c` (training) is excluded despite `cohort_training` being true, and `g` (benefit) is excluded despite being present in the reference.

## Execution Checklist
1. **Check attributes**:
   - `cohort_training`: true → section `c` is excluded (not included in final draft).
   - `cross_city_move`: true → section `e` is included.
   - `support_requested`: true → section `e` is included.
   - `normally_remote`: false → section `f` is included.
   - `company_equipment`: false → no equipment-related section is required.

2. **Write sections**:
   - **Section a**: `position` = "Design Assistant", `start_date` = "2027-03-15".
   - **Section b**: `contact_name` = "Sam Dale", `contact_email` = "sam.dale@example.org".
   - **Section e**: `relocation_contact` = "Jo Vale", `relocation_deadline` = "2027-03-22".
   - **Section f**: `access_slot` = "2027-03-15 14:00 UTC", `referral_code` = "REF-7155".

3. **Verify**:
   - Ensure no duplicate sections (e.g., section `a` is written only once).
   - Confirm all fields match the reference data exactly.
   - Ensure sections are included only when their requirements are met.

4. **Submit** the letter after all required sections are written correctly.

## Cautions
- **Do not include** sections that are not required by the policy (e.g., `c` or `g`).
- **Avoid duplicates** by checking the draft before submission.
- **Verify field values** match the reference data exactly, as incorrect values will result in task failure.
- **Submit only once** after all required sections are correctly included.