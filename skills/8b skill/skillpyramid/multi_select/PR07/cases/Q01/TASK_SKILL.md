# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based check applicability rules and submit compliant reports with findings and evidence.

## Possible Strategies
1. Determine applicable checks using attribute relationships from the retrieved skill
2. Inspect required checks in parallel to optimize tool call budget
3. Collect findings and evidence IDs systematically
4. Submit comprehensive reports with proper decision logic

## Retrieved Lessons
- The supplier-application-check-applicability-rules skill establishes:
  - Check A is always required
  - Check D is required for platform settlements
  - Check E is required for non-none data access
  - Check F is required for onsite services
  - Premium tier requires check B
  - Direct settlements require check C

## Execution Checklist
1. **Inspect Check A** (Entity Identity) using `inspect("P1", "A")` - Required for all applications
2. **Inspect Check D** (Platform Payment Authorization) using `inspect("P1", "D")` - Required for platform settlements
3. **Inspect Check E** (Data Processing Terms) using `inspect("P1", "E")` - Required for anonymous data access
4. **Inspect Check F** (Onsite Staff Credentials) using `inspect("P1", "F")` - Required for onsite services
5. **Collect Findings**: Gather `finding` and `evidence_id` from all inspect calls
6. **Submit Report**: Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})` 
   - Approve if all findings are "consistent"
   - Request changes if any finding is defective

## Cautions
- Always inspect mandatory checks (A, E) first
- Complete all applicable checks regardless of intermediate defects
- Defective findings require request_changes decision
- Settlement channel/region combinations may affect check requirements
- The policy is fixed across all applications

Current observations and environment feedback always override this skill.