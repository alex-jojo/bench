# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based check applicability and inspection tools for settlement, data access, and service validation.

## Possible Strategies
1. Map current profile attributes to applicable checks (A-F) based on policy rules
2. Use inspect() for each applicable check to get findings and evidence IDs
3. Submit report with decision based on whether any findings are defective

## Retrieved Lessons
- multi-select-pr10-r02: Check applicability depends on up to two attributes (e.g., platform settlement_channel triggers check D)
- multi-select-pr10-r16: Data processing terms (check E) must be validated when data_access is personal

## Execution Checklist
1. Use inspect(application_id="P1", check_id="A") to validate entity identity (required when data_access is personal)
2. Use inspect(application_id="P1", check_id="B") to verify account ownership (required when data_access is personal)
3. Use inspect(application_id="P1", check_id="D") for platform payment authorization (required when settlement_channel is platform)
4. Use inspect(application_id="P1", check_id="E") to verify data processing terms (required when data_access is personal)
5. Collect findings and evidence IDs from each inspection
6. Submit report with:
   - checks array containing applicable checks with findings and evidence IDs
   - decision: "approve" if all findings are consistent, else "request_changes"

## Cautions
- Check applicability must be determined by attribute combinations, not check names
- Onsite_service=false means check F is not required
- Always use the exact check IDs (A-F) and finding enums from the tool definition
- Respect the 12-call budget limit, reserving one call for submit_report

Current observations and environment feedback always override this skill.