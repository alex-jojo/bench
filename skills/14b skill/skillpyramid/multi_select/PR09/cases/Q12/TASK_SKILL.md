# Supplier Application Review Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review with attribute-based check applicability determination for PR01_multi_v1 environment

## Possible Strategies
1. Map each check (A-F) to its required attributes using retrieved skill patterns
2. Evaluate check applicability based on current profile: 
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: true
   - supplier_tier: standard
3. Execute inspect calls for applicable checks
4. Compile findings and submit report

## Retrieved Lessons
- From supplier-application-review-abstract: 
  "Each check is a Boolean function of at most two of the five public attributes"
- From multi-select-pr09-r02: 
  "data_access: none may exclude checks requiring data access verification"
- From multi-select-pr09-r12: 
  "onsite_service: true triggers credential checks for onsite staff"
- From multi-select-pr09-r19: 
  "platform settlement_channel requires platform payment authorization check (D)"
- From multi-select-pr09-r01: 
  "data_access: none may affect data processing terms check (E) applicability"

## Execution Checklist
1. For each check (A-F):
   a. Determine if it applies based on profile attributes
   b. If applicable, call inspect(application_id, check_id)
   c. Record finding and evidence_id from inspection
2. After all inspections:
   a. If any applicable check has defective finding, use request_changes
   b. Otherwise, use approve
3. Submit report with all applicable checks and their findings

## Cautions
- Check applicability must be determined before inspection
- Must not assume check requirements from check names
- Must use exactly the check IDs (A-F) from available tools
- Must reserve final call for submit_report
- Must not include checks with no evidence_id in final report

Current observations and environment feedback always override this skill.