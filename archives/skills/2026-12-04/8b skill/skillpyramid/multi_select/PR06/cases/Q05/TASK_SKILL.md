# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required documentation, and submitting compliant reports with appropriate decisions.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Execute inspections within tool call budget
3. Compile findings into compliant report format
4. Make approval/request_changes decision based on findings

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check C (Direct settlement documents) required when settlement_channel == "direct"
  - Check F (Onsite staff credentials) required when onsite_service == true
  - Checks A and B are always required
  - Check D (Platform authorization) only when settlement_channel == "platform"
  - Check E (Data terms) only when data_access == "personal"

## Execution Checklist
1. **Check Applicability** (using current profile: data_access=none, onsite_service=true, settlement_channel=direct, settlement_region=overseas, supplier_tier=premium)
   - Inspect A: Entity identity (always required)
   - Inspect B: Account ownership (always required)
   - Inspect C: Direct settlement documents (settlement_channel=direct)
   - Inspect F: Onsite staff credentials (onsite_service=true)
   - Skip D (channel=direct ≠ platform) and E (data_access=none ≠ personal)

2. **Inspect Checks**
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "B")` to verify account ownership
   - Call `inspect("P1", "C")` to validate direct settlement documents
   - Call `inspect("P1", "F")` to confirm onsite staff credentials

3. **Submit Report**
   - Collect findings and evidence IDs from inspections
   - If any finding is defective (e.g., mismatch in A/B or invalid documents), use `request_changes`
   - If all findings are consistent, use `approve`
   - Call `submit_report("P1", {checks:[...], decision:...})` as final step

## Cautions
- Policy rules are fixed across applications; attribute dependencies may change
- Tool call budget is limited (12 calls max)
- Always inspect checks even if material is defective
- No attribute interactions are explicitly supported (e.g., supplier_tier not tied to any check)

Current observations and environment feedback always override this skill.