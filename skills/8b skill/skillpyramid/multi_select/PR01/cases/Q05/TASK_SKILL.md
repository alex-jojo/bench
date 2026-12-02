# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting materials, and submitting findings while adhering to the fixed review policy.

## Possible Strategies
1. Use attribute-based rules to identify required checks
2. Inspect all always-required checks (A, B) first
3. Inspect conditional checks based on attribute values
4. Complete all applicable checks regardless of findings
5. Submit findings with evidence IDs from successful inspections

## Retrieved Lessons
- Always inspect checks A (Entity Identity) and B (Account Ownership) first
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check F (Onsite Staff Credentials) applies when onsite_service is true
- Checks C and D are mutually exclusive
- Data access level affects Check E applicability
- Supplier tier may influence some checks but has unresolved dependencies

## Execution Checklist
1. **Inspect Check A** (Entity Identity) using `inspect("P1","A")`  
   - Required always  
   - Verify applicant name matches credential  

2. **Inspect Check B** (Account Ownership) using `inspect("P1","B")`  
   - Required always  
   - Compare account owner's entity ID with applicant  

3. **Inspect Check C** (Direct Settlement Documents) using `inspect("P1","C")`  
   - Required since settlement_channel is direct  
   - Validate document number, issuer verification, and validity  

4. **Inspect Check F** (Onsite Staff Credentials) using `inspect("P1","F")`  
   - Required since onsite_service is true  
   - Verify staff employer and credential validity  

5. **Submit Report** using `submit_report("P1",{checks:[...],decision:"approve"})`  
   - Include findings and evidence IDs from inspections  
   - Use "request_changes" if any defective findings are detected  

## Cautions
- Budget constraints limit the number of inspections (12 calls max)
- Some check dependencies (like supplier tier) have unresolved rules
- Always inspect checks A and B first regardless of attributes
- Check C and D are mutually exclusive - only inspect one per application
- Final decision depends on all findings, even if some are defective

Current observations and environment feedback always override this skill.