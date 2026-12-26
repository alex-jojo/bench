# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting material evidence, and submitting compliant reports with final decisions.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect each applicable check's material evidence
3. Compile findings with evidence IDs
4. Submit report with final decision (approve/request_changes)

## Retrieved Lessons
- Always inspect checks A and B first
- Check C and D are mutually exclusive
- Check E is required for personal data access
- Check D is required for platform settlement channel
- Complete all applicable checks regardless of findings

## Execution Checklist
1. **Check A (Entity Identity)**: 
   - Inspect using `inspect("P1","A")`
   - Verify applicant name matches credential
   - Record finding (consistent/mismatch) and evidence ID

2. **Check B (Account Ownership)**: 
   - Inspect using `inspect("P1","B")`
   - Compare account owner's entity ID with applicant
   - Record finding (consistent/mismatch) and evidence ID

3. **Check D (Platform Payment Authorization)**: 
   - Inspect using `inspect("P1","D")`
   - Verify authorizing entity and signature
   - Record finding (consistent/invalid) and evidence ID

4. **Check E (Data Processing Terms)**: 
   - Inspect using `inspect("P1","E")`
   - Confirm purpose limitations, access controls, deletion terms
   - Record finding (consistent/missing) and evidence ID

5. **Final Submission**:
   - Use `submit_report("P1",{checks:[...],decision:"approve/request_changes"})`
   - Include all applicable checks with findings and evidence IDs
   - Use "request_changes" if any defective findings are detected

## Cautions
- Check C and D are mutually exclusive (only one applies)
- Always inspect checks A and B first
- Tool call budget is limited to 12 calls
- Defective material requires additional inspection
- Submission finalizes the review process
- Do not inspect non-applicable checks to conserve budget

Current observations and environment feedback always override this skill.