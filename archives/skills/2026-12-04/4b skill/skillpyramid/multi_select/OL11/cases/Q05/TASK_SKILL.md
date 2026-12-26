# Onboarding Letter Section Inclusion Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare the onboarding letter by including sections based on employee attributes (cohort_training, normally_remote) and work order flags (company_equipment, cross_city_move, support_requested).

## Possible Strategies
1. **Always Required Sections**: Sections `a` (position/start date) and `b` (contact info) are always included.
2. **Conditional Sections**: 
   - Section `e` (relocation details) is included if `cross_city_move` is true.
   - Section `f` (access slot) is included if `normally_remote` is false.
3. **Excluded Sections**: 
   - Section `c` (training) is excluded if `cohort_training` is true but `normally_remote` is true.
   - Section `d` (handover) is excluded if `support_requested` is false.

## Retrieved Lessons
- **multi-select-ol11-r03**: Attribute-based section selection strategy (e.g., `cross_city_move` triggers section `e`).
- **multi-select-ol11-r18**: Flag-based section inclusion logic (e.g., `normally_remote` determines section `f`).
- **multi-select-ol11-r05**: Attribute prioritization methodology (e.g., `cohort_training` does not mandate section `c` if `normally_remote` is true).

## Execution Checklist
1. **Check Attributes**: 
   - `cohort_training` is true, `normally_remote` is true.
   - `cross_city_move` is false, `support_requested` is false.
   - `company_equipment` is false.
2. **Include Always Required Sections**: 
   - Section `a` (position: "Design Assistant", start_date: "2027-02-08").
   - Section `b` (contact_name: "Casey Moss", contact_email: "casey.moss@example.org").
3. **Include Conditional Sections**: 
   - Section `e` (relocation_contact: "Jo Vale", relocation_deadline: "2027-02-15") is not included because `cross_city_move` is false.
   - Section `f` (access_slot: "2027-02-08 11:00 UTC") is not included because `normally_remote` is true.
4. **Exclude Unnecessary Sections**: 
   - Section `c` (training_session: "TR-4803", training_date: "2027-02-09") is excluded despite `cohort_training` being true.
   - Section `d` (handover_method: "courier delivery", handover_date: "2027-02-05") is excluded because `support_requested` is false.
   - Section `g` (benefit_name: "book voucher") is excluded as per policy.

## Cautions
- Ensure sections are only included when required by at least one applicable attribute/flag combination.
- Verify field values match reference data exactly.
- If `normally_remote` is false, include section `f` with `access_slot`.
- If `support_requested` is true, include section `e` with `relocation_contact` and `relocation_deadline`.
- If `cohort_training` is true, include section `c` with `training_session` and `training_date` unless overridden by other attributes.