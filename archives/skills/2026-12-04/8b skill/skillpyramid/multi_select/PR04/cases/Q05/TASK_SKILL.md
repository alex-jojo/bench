# Supplier Application Review with Conditional Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conduct supplier application review by inspecting checks based on attributes like supplier tier, settlement channel, data access, and onsite service. Submit a report with findings and decision.

## Possible Strategies
1. Inspect mandatory Check A (Entity Identity) first
2. Evaluate conditional checks based on attributes:
   - Check B (Account ownership) if supplier_tier is premium
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check D (Platform authorization) if settlement_region is overseas
   - Check F (Onsite credentials) if onsite_service is true
3. Inspect all applicable checks in any order
4. Submit report with findings and decision

## Retrieved Lessons
- Always inspect Check A for entity verification
- Check B applies to premium tier suppliers
- Check C required for direct settlements
- Check D applies to overseas settlements
- Check F required for onsite services
- Defective findings require request_changes

## Execution Checklist
1. Call `inspect("P1", "A")` - Entity identity verification (required)
2. Call `inspect("P1", "B")` - Account ownership (premium tier)
3. Call `inspect("P1", "C")` - Direct settlement documents (direct channel)
4. Call `inspect("P1", "D")` - Platform authorization (overseas region)
5. Call `inspect("P1", "F")` - Onsite staff credentials (onsite service)
6. After all inspections, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always inspect Check A first as a prerequisite
- Verify attribute conditions before inspecting conditional checks
- Reserve final call for submission
- Use request_changes if any findings are defective
- Ensure all applicable checks are inspected before submission

Current observations and environment feedback always override this skill.