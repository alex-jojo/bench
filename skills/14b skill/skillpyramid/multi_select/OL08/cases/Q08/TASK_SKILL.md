# Onboarding Letter Section Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters by evaluating work order flags against predefined inclusion rules and populating required sections with reference data.

## Possible Strategies
1. Use `evaluate-flags-for-section-inclusion` to determine required sections based on flag states
2. Map reference data fields to appropriate section templates
3. Append each required section to the draft using write_section
4. Submit the complete draft when all sections are correctly included

## Retrieved Lessons
- **evaluate-flags-for-section-inclusion**: Provides core logic for flag-to-section mapping (e.g., support_requested → section e, always-required sections a/b)
- **multi-select-ol08-r18**: Confirms section d is required when handover_method/date are present in reference data
- **multi-select-ol08-r17**: Highlights that access_slot presence triggers section f regardless of normally_remote flag state

## Execution Checklist
1. **Verify always-required sections**:
   - Section a (position/start_date): Use `reference.position` and `reference.start_date`
   - Section b (contact_info): Use `reference.contact_name` and `reference.contact_email`

2. **Check conditional sections**:
   - Section d (handover_details): Required if `reference.handover_method` and `reference.handover_date` exist
   - Section e (relocation_details): Required if `support_requested` is true (use `reference.relocation_contact` and `reference.relocation_deadline`)
   - Section f (access_slot): Required if `reference.access_slot` exists

3. **Populate sections**:
   - Use `write_section("a", {position: "Design Assistant", start_date: "2027-03-01"})`
   - Use `write_section("b", {contact_name: "Casey Moss", contact_email: "casey.moss@example.org"})`
   - Use `write_section("d", {handover_method: "desk pickup", handover_date: "2027-02-27"})`
   - Use `write_section("e", {relocation_contact: "Jo Vale", relocation_deadline: "2027-03-08"})`
   - Use `write_section("f", {access_slot: "2027-03-01 11:00 UTC"})`

4. **Submit draft** when all required sections are included without duplication

## Cautions
- Never modify field values - copy them directly from `work_order.reference`
- Avoid duplicate sections which invalidate the submission
- Section inclusion depends on flag states and reference data presence, not assumptions about employee type
- Verify `access_slot` presence triggers section f even when `normally_remote` is false

Current observations and environment feedback always override this skill.