# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by identifying applicable checks based on attribute combinations and submitting a compliant report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute-based rules:
   - **Check C (Direct settlement documents)**: Required when `settlement_channel` is "direct"
   - **Check E (Data processing terms)**: Required when `data_access` is "personal"
   - **Check A (Entity identity)**: Always required
   - **Check B (Account ownership)**: Always required

2. Inspect all applicable checks to gather findings and evidence.

3. Compile findings into a compliant report and submit with appropriate decision.

## Retrieved Lessons
- **Check C**: Direct settlement documents apply when `settlement_channel` is "direct" (retrieved from multi-select-pr08-r10)
- **Check E**: Data processing terms apply when `data_access` is "personal" (retrieved from supplier-application-review-rules)
- **Check A/B**: Always required regardless of tier (retrieved from multi-select-pr08-r19)

## Execution Checklist
1. **Check C (Direct settlement documents)**:
   - Call: `inspect("P1", "C")`
   - Verify: Document number, issuer verification, and validity on application date

2. **Check E (Data processing terms)**:
   - Call: `inspect("P1", "E")`
   - Verify: Purpose limitations, access controls, and deletion terms

3. **Check A (Entity identity)**:
   - Call: `inspect("P1", "A")`
   - Verify: Applicant's name matches credential

4. **Check B (Account ownership)**:
   - Call: `inspect("P1", "B")`
   - Verify: Account owner's entity ID matches applicant's

5. **Submit Report**:
   - Call: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Decision: "approve" if all findings are consistent, "request_changes" if any check has defective findings

## Cautions
- Always inspect checks A and B even if tier is "standard" (no explicit rule for standard tier)
- Ensure all applicable checks are inspected regardless of findings
- Use correct evidence IDs from inspect calls
- Reserve one call for submission

Current observations and environment feedback always override this skill.