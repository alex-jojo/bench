# Supplier Application Conditional Check Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by conditionally executing checks based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Map each check to its required attributes using retrieved skill patterns
2. Execute inspect calls for applicable checks
3. Compile findings and evidence from inspections
4. Submit report with decision based on findings

## Retrieved Lessons
- From supplier-application-review-policy-attribute-based: 
  - Each check is a Boolean function of at most two attributes
  - settlement_channel (direct/platform) determines checks C and D
  - data_access (none/anonymous/personal) determines check E
  - onsite_service (true/false) determines check F
- From multi-select-pr05-r02/r03/r12/r18/r01: 
  - Direct settlement_channel requires check C
  - Anonymous data_access requires check E
  - False onsite_service excludes check F

## Execution Checklist
1. Identify applicable checks based on profile:
   - Check C (Direct settlement documents) if settlement_channel = direct
   - Check E (Data processing terms) if data_access = anonymous
2. For each applicable check:
   a. Call inspect(application_id, check_id)
   b. Record finding and evidence_id from response
3. Submit report with:
   - All applicable checks (C and E in this case)
   - Decision: approve if all findings are consistent, else request_changes

## Cautions
- Never assume checks are applicable beyond the 2-attribute rule
- Must use exact check IDs (C, E) and finding enums from tool definitions
- Must stay within 12-call budget including submission
- Must not include checks A, B, D, F when their conditions are not met

Current observations and environment feedback always override this skill.