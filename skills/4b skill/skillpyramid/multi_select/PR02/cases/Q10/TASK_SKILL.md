# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application using the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicable checks (A–F). Submit a report with findings and decision (approve or request_changes).

## Possible Strategies
1. **Identify applicable checks** based on public attributes and retrieved rules.  
2. **Inspect each applicable check** using the `inspect` tool.  
3. **Compile findings** and submit a report with `submit_report`.  

## Retrieved Lessons
- **Check A (Entity Identity)**: Required when `supplier_tier = "standard"` (from multi-select-pr02-r14).  
- **Check B (Account Ownership)**: Required when `supplier_tier = "standard"` (from multi-select-pr02-r14).  
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel = "direct"` (from multi-select-pr02-r14).  
- **Check E (Data Processing Terms)**: Required when `data_access = "personal"` (from multi-select-pr02-r14).  
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service = "true"` (from multi-select-pr02-r14).  

## Execution Checklist
1. **Inspect Check A**:  
   - **Check ID**: A  
   - **Applicability**: `supplier_tier = "standard"` (current profile: standard).  
   - **Action**: Call `inspect("P1", "A")`.  

2. **Inspect Check B**:  
   - **Check ID**: B  
   - **Applicability**: `supplier_tier = "standard"` (current profile: standard).  
   - **Action**: Call `inspect("P1", "B")`.  

3. **Inspect Check C**:  
   - **Check ID**: C  
   - **Applicability**: `settlement_channel = "direct"` (current profile: direct).  
   - **Action**: Call `inspect("P1", "C")`.  

4. **Inspect Check E**:  
   - **Check ID**: E  
   - **Applicability**: `data_access = "personal"` (current profile: personal).  
   - **Action**: Call `inspect("P1", "E")`.  

5. **Inspect Check F**:  
   - **Check ID**: F  
   - **Applicability**: `onsite_service = "true"` (current profile: true).  
   - **Action**: Call `inspect("P1", "F")`.  

6. **Submit Report**:  
   - **Action**: Call `submit_report("P1", {checks: [A, B, C, E, F], decision: "request_changes" if any defect found, else "approve"})`.  

## Cautions
- **Check D (Platform Payment Authorization)**: Not required (settlement_channel is "direct").  
- **Check A**: If findings show a mismatch (e.g., "subject_identity_mismatch"), use `request_changes`.  
- **Check B**: If findings show an "account_owner_mismatch", use `request_changes`.  
- **All checks must be inspected** even if defects are found.  
- **Use evidence IDs** from successful inspections for findings.  

Current observations and environment feedback always override this skill.