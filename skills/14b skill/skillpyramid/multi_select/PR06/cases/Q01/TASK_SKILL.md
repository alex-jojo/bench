# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and approval decision based on check-specific attribute dependencies

## Possible Strategies
1. Map each check (A-F) to its attribute dependencies using the organization's fixed policy
2. Execute inspect() for all applicable checks based on current application profile
3. Aggregate findings and evidence IDs from inspection results
4. Use findings to determine if any material defects require request_changes
5. Submit final report with submit_report()

## Retrieved Lessons
- Check applicability depends on combinations of settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes
- Platform settlement_channel requires check D (Platform payment authorization)
- Anonymous data_access may require check E (Data processing terms)
- Onsite_service=true may require check F (Onsite staff credentials)

## Execution Checklist
1. Use inspect() for each check (A-F) where attributes match required dependencies:
   - Check A: Always required (entity identity verification)
   - Check B: Always required (account ownership verification)
   - Check C: Required if settlement_channel=direct
   - Check D: Required if settlement_channel=platform
   - Check E: Required if data_access=personal or anonymous
   - Check F: Required if onsite_service=true

2. For each inspection result:
   - Record check_id, finding, and evidence_id
   - Note if finding is defective (e.g., "platform_authorization_invalid")

3. After all inspections:
   - If any applicable finding is defective, set decision=request_changes
   - Else, set decision=approve

4. Call submit_report() with:
   - application_id from current profile
   - checks array with all applicable checks and their findings/evidence
   - decision based on material consistency

## Cautions
- Never inspect more than 11 checks before reserving the final call for submit_report()
- Always use exact finding enums from tool definition (e.g., "platform_authorization_invalid")
- Material defects still require inspection and reporting
- Must use current application_id from profile, not previous episodes

Current observations and environment feedback always override this skill.