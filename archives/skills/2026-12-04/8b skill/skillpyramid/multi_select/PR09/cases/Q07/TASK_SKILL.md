# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks using atomic validation for entity identity (Check A) and onsite staff credentials (Check F), while maintaining distinct workflows for other checks based on application attributes.

## Possible Strategies
1. Inspect mandatory checks A (entity identity) and F (onsite credentials) using atomic validation
2. Evaluate conditional checks based on application attributes:
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check B (Account ownership) always required
   - Check D (Platform payment authorization) if settlement_region is overseas or channel is platform
   - Check E (Data processing terms) if data_access is personal
3. Collect findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Always inspect Check A (entity identity) and Check F (onsite credentials) using atomic validation
- Check B (account ownership) is always required
- Check C (direct settlement documents) applies when settlement_channel is direct
- Check D (platform authorization) applies when settlement_region is overseas or channel is platform
- Check E (data terms) applies when data_access is personal

## Execution Checklist
1. **Inspect Check A (Entity identity)**  
   - Use atomic skill for entity identity verification  
   - Verify applicant's name matches credential  
   - Evidence ID: M1  

2. **Inspect Check B (Account ownership)**  
   - Compare account owner's entity ID with applicant's  
   - Evidence ID: M2  

3. **Inspect Check C (Direct settlement documents)**  
   - Verify document number, issuer, and validity on application date  
   - Evidence ID: M3  

4. **Inspect Check F (Onsite staff credentials)**  
   - Validate staff member's employer and credential validity  
   - Evidence ID: M6  

5. **Submit Report**  
   - Include findings from all applicable checks  
   - Use `request_changes` if any check has defective findings  
   - Reserve one call for `submit_report` after completing inspections  

## Cautions
- Always inspect Check A and F even if other checks fail
- Check B has no attribute dependencies and must be inspected
- Check C depends solely on `settlement_channel == "direct"`
- Check D depends on `settlement_region == "overseas"` or `settlement_channel == "platform"`
- Check E depends solely on `data_access == "personal"`
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.