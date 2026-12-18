# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying conditional checks based on attributes while reusing mandatory entity verification operations. The skill ensures all applicable checks are completed according to the fixed review policy.

## Possible Strategies
1. Execute mandatory checks A (Entity Identity) and B (Account Ownership) first
2. Inspect conditional checks based on application attributes:
   - Check D (Platform Payment Authorization) for platform settlement channel
   - Check E (Data Processing Terms) for personal data access
   - Check F (Onsite Staff Credentials) for onsite service requirement
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Always execute checks A and B first for entity verification
- Conditional checks depend on specific attribute combinations:
  - D: settlement_channel = platform
  - E: data_access = personal
  - F: onsite_service = true
- Mandatory checks must precede conditional evaluations
- All applicable checks must be completed even after finding defects

## Execution Checklist
1. **Mandatory Checks** (Always Required):
   - Inspect A: Entity identity (applicant name vs credential)
   - Inspect B: Account ownership (entity ID match)
   - Verify findings from shared skill for consistency

2. **Conditional Checks** (Attribute-Based):
   - If settlement_channel is platform → inspect D: Platform payment authorization
   - If data_access is personal → inspect E: Data processing terms
   - If onsite_service is true → inspect F: Onsite staff credentials

3. **Final Submission**:
   - Compile all applicable checks with findings and evidence IDs
   - Use request_changes if any check has defective findings
   - Submit report with decision (approve/request_changes)

## Cautions
- Attribute combinations determine check applicability, not check names
- Always verify check conditions against current application attributes
- Complete all applicable checks even after finding defects
- Ensure mandatory checks (A/B) are executed before conditional checks
- Do not reuse check logic from other skills - this skill is self-contained

Current observations and environment feedback always override this skill.