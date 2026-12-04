# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using six predefined checks (A-F) and submit a report with findings, ensuring compliance with organizational policy.

## Possible Strategies
1. Map each check to its relevant attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Use inspect() for all applicable checks based on the current application profile
3. Compile findings and evidence IDs from inspections
4. Submit report with decision: approve if all findings are consistent, request_changes if any finding is defective

## Retrieved Lessons
- Checks C (Direct settlement documents) and F (Onsite staff credentials) are applicable when settlement_channel is direct and onsite_service is true, respectively
- Data processing terms (Check E) may be inapplicable when data_access is "none"
- Must use exact check IDs (A-F) and finding enums from the tool definitions

## Execution Checklist
1. Use inspect(application_id, check_id) for applicable checks:
   - Check C when settlement_channel is direct (current application: direct)
   - Check F when onsite_service is true (current application: true)
   - Check A and B as they are often required regardless of attributes (based on prior examples)
2. Collect finding and evidence_id from each successful inspection
3. Submit report with all applicable checks and decision:
   - Use "approve" if all findings are "consistent"
   - Use "request_changes" if any finding is defective

## Cautions
- Must strictly follow the 12-call budget limit
- Must not assume material validity - defective materials still require inspection
- Must use exact check IDs (A-F) and finding enums from the tool definitions
- Must not include duplicate or extra checks in the report

Current observations and environment feedback always override this skill.