# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying conditional checks based on attributes while reusing mandatory entity verification operations. The review includes inspecting checks A, B, D, and E based on the application's attributes.

## Possible Strategies
1. Execute mandatory checks A (Entity Identity) and B (Account Ownership) first
2. Inspect conditional checks based on attributes:
   - Check D (Platform Payment Authorization) for platform settlement channel
   - Check E (Data Processing Terms) for personal data access
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- **Mandatory Checks**: Always execute A and B through shared skill for entity verification
- **Conditional Logic**: 
  - Check D applies when settlement_channel is platform
  - Check E applies when data_access is personal
- **Order Requirement**: Mandatory checks must precede conditional evaluations
- **Defect Handling**: Request changes if any check has defective findings

## Execution Checklist
1. **Inspect Check A (Entity Identity)**:
   - Command: `inspect("P1", "A")`
   - Expected Finding: "consistent" if applicant's name matches credential
   - Evidence ID: From inspect call

2. **Inspect Check B (Account Ownership)**:
   - Command: `inspect("P1", "B")`
   - Expected Finding: "consistent" if entity IDs match
   - Evidence ID: From inspect call

3. **Inspect Check D (Platform Payment Authorization)**:
   - Command: `inspect("P1", "D")`
   - Expected Finding: "consistent" if authorizing entity and signature are valid
   - Evidence ID: From inspect call

4. **Inspect Check E (Data Processing Terms)**:
   - Command: `inspect("P1", "E")`
   - Expected Finding: "consistent" if purpose limitations, access controls, and deletion terms are present
   - Evidence ID: From inspect call

5. **Submit Report**:
   - Command: `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`
   - Include all applicable checks with findings and evidence IDs
   - Decision: "approve" if all checks are consistent, else "request_changes"

## Cautions
- Policy depends on exact attribute pairs (settlement_channel, data_access, supplier_tier)
- Assume no defaults for required checks (A and B must always be executed)
- Conditional checks (D and E) are attribute-specific and must be validated against current application attributes
- If any check has defective findings, use "request_changes" but continue inspecting remaining checks
Current observations and environment feedback always override this skill.