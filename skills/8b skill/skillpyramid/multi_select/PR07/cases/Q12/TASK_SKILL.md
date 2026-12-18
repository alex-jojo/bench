# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying conditional checks based on attributes while reusing mandatory entity verification operations. The skill determines applicable checks, inspects materials, and submits findings with a decision.

## Possible Strategies
1. Execute mandatory checks A (Entity Identity) and B (Account Ownership) first
2. Inspect conditional checks based on application attributes:
   - Check D (Platform Payment Authorization) if settlement_channel is "platform"
   - Check F (Onsite Staff Credentials) if onsite_service is "true"
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Always execute checks A and B first for entity verification
- Conditional checks (D/F) depend on specific attribute values
- Mandatory checks must precede conditional evaluations
- Data processing terms (E) are only required for "personal" data access
- Onsite service checks (F) require staff credential validation

## Execution Checklist
1. **Mandatory Checks** (Always required):
   - Inspect A: Entity Identity - Compare applicant name with credential
   - Inspect B: Account Ownership - Compare entity ID with account owner

2. **Conditional Checks** (Based on attributes):
   - Since settlement_channel is "platform" → Inspect D: Platform Payment Authorization
   - Since onsite_service is "true" → Inspect F: Onsite Staff Credentials

3. **Final Submission**:
   - Compile findings from A, B, D, and F
   - Use `submit_report` with all applicable checks and evidence IDs
   - Decide: 
     - `approve` if all checks are consistent
     - `request_changes` if any check has defective findings

## Cautions
- Ensure mandatory checks (A/B) are completed before conditional checks
- Verify attribute conditions match check requirements (e.g., "platform" for D)
- Complete all applicable checks even if defects are found
- Do not assume check requirements based on attribute names

Current observations and environment feedback always override this skill.