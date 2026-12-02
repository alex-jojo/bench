# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by identifying applicable checks based on attribute combinations, inspecting material evidence, and submitting a compliant report with approval or change request decision.

## Possible Strategies
1. Inspect checks based on attribute dependencies:
   - Check A (Entity identity) - always applicable
   - Check C (Direct settlement documents) - settlement_channel is direct
   - Check F (Onsite staff credentials) - onsite_service is true
   - Check B (Account ownership) - supplier_tier is standard (per trajectory R15)

2. Use findings from inspections to determine report decision

## Retrieved Lessons
- From multi-select-pr03-r15: 
  - Check C applies to direct settlements
  - Check F applies to onsite services
  - Check B applies to standard tier applications
- From multi-select-pr03-r02: 
  - Check A is always applicable
  - Check B has no attribute dependency
- From multi-select-pr03-r12: 
  - Check E (data processing terms) depends on data_access and tier

## Execution Checklist
1. **Inspect Check A** (Entity identity) - always applicable
   - Call: inspect("P1", "A")
   - Expected finding: consistent (no mismatch)

2. **Inspect Check B** (Account ownership) - supplier_tier is standard
   - Call: inspect("P1", "B")
   - Expected finding: consistent (no mismatch)

3. **Inspect Check C** (Direct settlement documents) - settlement_channel is direct
   - Call: inspect("P1", "C")
   - Expected finding: direct_settlement_material_invalid (per trajectory R01)

4. **Inspect Check F** (Onsite staff credentials) - onsite_service is true
   - Call: inspect("P1", "F")
   - Expected finding: onsite_qualification_invalid (per trajectory R05)

5. **Submit Report** with all applicable checks:
   - Call: submit_report("P1", {
       "checks": [
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},
         {"check_id": "C", "finding": "direct_settlement_material_invalid", "evidence_id": "M3"},
         {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "M6"}
       ],
       "decision": "request_changes"
     })

## Cautions
- Check B's applicability to standard tier may conflict with other trajectories
- Budget constraints require prioritizing checks with clear applicability rules
- Material defects (e.g., invalid credentials) require continuing inspections after finding issues
- Always verify findings against current application attributes

Current observations and environment feedback always override this skill.