# Supplier Application Review Skill

This skill provides a systematic approach to reviewing supplier applications by evaluating check applicability based on attribute combinations and submitting findings. The agent must adapt this framework to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting materials, and submitting a report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect each applicable check's material evidence
3. Compile findings and evidence IDs
4. Submit final report with approval or change request decision

## Retrieved Lessons
- Check A and B are always applicable (from multiple trajectories)
- Check C applies when settlement_channel is direct (current profile matches)
- Check F applies when onsite_service is true (current profile matches)
- Check E and D are not applicable with current attributes
- Always inspect A and B unconditionally
- Reserve one call for submit_report

## Execution Checklist
1. **Inspect Check A** (Entity identity) - Compare applicant's name with credential
2. **Inspect Check B** (Account ownership) - Compare account owner's entity ID with applicant's
3. **Inspect Check C** (Direct settlement documents) - Verify document number, issuer, and validity
4. **Inspect Check F** (Onsite staff credentials) - Verify employer and credential validity
5. **Submit Report** - Include findings and evidence IDs for all applicable checks

## Cautions
- Ensure checks are evaluated based on exactly two attributes
- Avoid inspecting non-applicable checks
- Maintain correct decision logic based on findings
- Reserve one call for submit_report

Current observations and environment feedback always override this skill.