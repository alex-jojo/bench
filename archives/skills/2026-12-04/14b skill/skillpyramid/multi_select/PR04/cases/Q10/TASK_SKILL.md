# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining check applicability based on public attributes, inspecting required checks, and submitting a report with findings.

## Possible Strategies
1. Use attribute-based logic to determine applicable checks
2. Inspect each applicable check using the `inspect` tool
3. Compile findings and evidence from inspections
4. Submit report with decision based on findings

## Retrieved Lessons
- Check C (Direct settlement documents) applies only when `settlement_channel` is direct
- Check F (Onsite staff credentials) applies only when `onsite_service` is true
- Check E (Data processing terms) applies when `data_access` is not "none"
- Check B (Account ownership) applies when `data_access` is not "none" and `supplier_tier` is standard
- Check A (Entity identity) may be universally required based on observed patterns

## Execution Checklist
1. Identify applicable checks based on public attributes:
   - Check C: If `settlement_channel` == "direct"
   - Check F: If `onsite_service` == true
   - Check E: If `data_access` != "none"
   - Check B: If `data_access` != "none" and `supplier_tier` == "standard"
   - Check A: Always inspect based on observed patterns

2. For each applicable check:
   - Call `inspect(application_id, check_id)`
   - Record finding and evidence_id from inspection results

3. Submit report:
   - Include all applicable checks with their findings and evidence
   - Use `request_changes` if any finding is defective
   - Use `approve` if all applicable findings are consistent

## Cautions
- Must strictly follow the 12-call budget limit
- Must use current application ID for all calls
- Must not assume material validity based on attribute checks alone
- Must handle defective material findings appropriately
- Check A's applicability may require further validation

Current observations and environment feedback always override this skill.