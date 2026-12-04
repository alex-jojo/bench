# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using a fixed policy that determines check applicability based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Identify applicable checks using attribute-based rules from historical records
2. Inspect each applicable check using the `inspect` tool
3. Submit report with findings and decision based on inspection results

## Retrieved Lessons
- Check E (Data processing terms) is required when `data_access` is not "none" (personal or anonymous)
- Check F (Onsite staff credentials) is only required when `onsite_service` is true
- Check C (Direct settlement documents) is only required when `settlement_channel` is direct
- Check D (Platform payment authorization) may be required when `settlement_channel` is platform and `settlement_region` is overseas (but not confirmed)
- Check A and B may have unresolved dependencies but are sometimes applied regardless of attributes

## Execution Checklist
1. Identify applicable checks based on public attributes:
   - Check E: Required when `data_access` is personal (current application)
   - Check F: Required when `onsite_service` is true (current application has false)
   - Check C: Required when `settlement_channel` is direct (current application has platform)
   - Check D: Consider when `settlement_channel` is platform (current application has platform) but not when `settlement_region` is domestic (current application)
   - Check A and B: Apply if no clear attribute rules (but may be required regardless of attributes)

2. For each applicable check:
   - Call `inspect(application_id, check_id)`
   - Record finding and evidence_id from the response

3. Compile findings into report:
   - Include only checks that were determined applicable
   - Use `request_changes` if any applicable finding is defective
   - Use `approve` if all applicable findings are consistent

4. Submit report using `submit_report(application_id, report)`

## Cautions
- Check D's applicability when `settlement_channel` is platform and `settlement_region` is domestic is unresolved
- Check A and B may have attribute dependencies not fully confirmed
- Always complete all applicable checks even if a defect is found
- Ensure only applicable checks are included in the report

Current observations and environment feedback always override this skill.