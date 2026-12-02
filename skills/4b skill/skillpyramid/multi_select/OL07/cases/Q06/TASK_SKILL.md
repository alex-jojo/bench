# Onboarding Letter Section Inclusion and Field Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and work order flags, ensuring correct field values from the reference data.

## Possible Strategies
1. Identify required sections based on the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. Map each section's requirements to the attributes using the policy.
3. Extract correct field values from the reference data for required sections.
4. Validate section inclusion against policy and submit the draft.

## Retrieved Lessons
- **Work Order Attributes (multi-select-ol07-r03):** 
  - `support_requested = false` → Exclude section e (relocation).
  - `company_equipment = false` → Exclude section d (handover method).
  - `normally_remote = true` → Include section f (access slot).
- **Field Accuracy (multi-select-ol07-r08):** 
  - Ensure field values match the reference data (e.g., access_slot must be "2027-02-15 09:30 UTC").
- **Employee Attributes (multi-select-ol07-r11):** 
  - Always required sections: a (position/start date), b (contact info).
  - Conditionally required sections: f (normally_remote).

## Execution Checklist
1. **Check Attributes:** 
   - `normally_remote = true` → Include section f.
   - `support_requested = false` → Exclude section e.
   - `company_equipment = false` → Exclude section d.
   - `cohort_training = false` → Exclude section c.
2. **Write Sections:**
   - **Section a (Position/Start Date):** Use `position` and `start_date` from reference.
   - **Section b (Contact Info):** Use `contact_name` and `contact_email` from reference.
   - **Section f (Access Slot):** Use `access_slot` from reference.
3. **Submit Draft:** 
   - Ensure no duplicate or unnecessary sections.
   - Confirm all fields match reference data.

## Cautions
- **Field Accuracy:** Verify all field values match the reference data (e.g., access_slot must be "2027-02-15 09:30 UTC").
- **Section Inclusion:** Only include sections required by policy (e.g., exclude section e if `support_requested = false`).
- **Policy Compliance:** Avoid adding sections not required by any two attributes (e.g., section d is excluded here).
- **Environment Feedback:** Current observations override the skill; adjust based on real-time data.