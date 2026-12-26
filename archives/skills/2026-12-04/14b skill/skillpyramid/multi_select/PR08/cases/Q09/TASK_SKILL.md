# Supplier Check Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks conditionally based on public attributes (settlement_channel, data_access, onsite_service) with attribute-specific triggers for checks (C/D for settlement_channel, E for data_access, F for onsite_service) and unresolved cases for checks A/B requiring further validation

## Possible Strategies
1. Evaluate settlement_channel: 
   - If "platform", apply check D (platform payment authorization)
2. Evaluate data_access: 
   - If "personal", apply check E (data processing terms)
3. Evaluate onsite_service: 
   - If true, apply check F (onsite staff credentials)
4. Inspect checks A (entity identity) and B (account ownership) regardless of attributes due to unresolved dependency patterns in historical data
5. Submit report with findings for all applicable checks

## Retrieved Lessons
- From conditional-supplier-check-application: Attribute-based check triggering logic for C/D/E/F
- From multi-select-pr08-r18: Check application for platform settlement and personal data access
- From multi-select-pr08-r19: Domestic settlement region handling
- From multi-select-pr08-r20: Tier-specific check applicability
- From multi-select-pr08-r05: Check D applies when settlement_channel=platform, Check E applies when data_access=personal

## Execution Checklist
1. Call inspect("P1", "D") to verify platform payment authorization (required due to settlement_channel=platform)
2. Call inspect("P1", "E") to check data processing terms (required due to data_access=personal)
3. Call inspect("P1", "A") to verify entity identity (unresolved dependency but required in historical cases)
4. Call inspect("P1", "B") to verify account ownership (unresolved dependency but required in historical cases)
5. Compile findings and evidence IDs from all inspections
6. Submit report with decision:
   - approve if all findings are "consistent"
   - request_changes if any finding is defective

## Cautions
- Must strictly follow the 12-call budget limit
- Must use current application_id "P1" for all calls
- Must not assume check applicability without evaluating attributes
- Must handle defective materials by inspecting them for evidence
- Check A/B applicability remains unresolved and requires further validation

Current observations and environment feedback always override this skill.