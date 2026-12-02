# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by determining applicable checks, inspecting required validations, and submitting a decision based on findings.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A-F)
2. Inspect each applicable check to obtain findings and evidence
3. Compile findings into a structured report
4. Submit decision based on consistency of findings

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Always inspect Check A (Entity Identity)
  - Check B (Account Ownership) required for premium tier
  - Check D (Platform Authorization) required for platform settlements
  - Check E (Data Terms) required for non-none data access
  - Check F (Onsite Credentials) required for onsite services

## Execution Checklist
1. **Determine Applicability**:
   - Check A: Always required
   - Check B: Supplier tier is premium ✅
   - Check D: Settlement channel is platform ✅
   - Check E: Data access is personal (not none) ✅
   - Check F: Onsite service is false ❌

2. **Inspect Required Checks** (max 12 calls):
   - Call `inspect("P1", "A")` → Verify entity identity consistency
   - Call `inspect("P1", "B")` → Validate account ownership match
   - Call `inspect("P1", "D")` → Confirm platform authorization
   - Call `inspect("P1", "E")` → Check data terms completeness

3. **Compile Findings**:
   - Collect `finding` (consistent/defective) and `evidence_id` from inspections
   - Example: `{"check_id": "A", "finding": "consistent", "evidence_id": "M1"}`

4. **Submit Report** (final call):
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Decision logic: Approve if all findings are consistent, otherwise request changes

## Cautions
- Premium tier applications always require Check B
- Platform settlements require Check D regardless of region
- Data access type (personal) triggers Check E
- Never skip mandatory checks (A, E)
- Reserve one call for submission (12th call)

Current observations and environment feedback always override this skill.