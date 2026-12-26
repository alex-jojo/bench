# Supplier Application Review Checklist

This skill provides a structured workflow for reviewing supplier applications by applying conditional checks based on application attributes. The agent must adapt the checklist to the current observation and environment feedback.

## Purpose
Apply conditional checks (A-F) to supplier applications based on attributes like settlement_channel, data_access, and onsite_service. Submit a report with findings and decision (approve/request_changes) after inspecting all applicable checks.

## Possible Strategies
1. Always inspect Check A (Entity identity) as a mandatory prerequisite
2. Inspect Check D (Platform payment authorization) when settlement_channel is "platform"
3. Inspect Check E (Data processing terms) when data_access is "anonymous"
4. Inspect Check F (Onsite staff credentials) when onsite_service is "true"
5. Collect findings from all applicable checks
6. Submit report with "request_changes" if any findings are defective, otherwise "approve"

## Retrieved Lessons
- From multi-select-pr04-r09: Entity identity (Check A) is always required, platform settlements require Check D, anonymous data access requires Check E, and onsite services require Check F
- From multi-select-pr04-r07: Conditional checks depend on at most two attributes (settlement_channel, data_access, supplier_tier)
- From multi-select-pr04-r20: Check A is mandatory, other checks depend on specific attribute values

## Execution Checklist
1. **Check A (Entity identity)**  
   - Always required  
   - Inspect using `inspect("P1","A")`  
   - Verify applicant's name matches credential  

2. **Check D (Platform payment authorization)**  
   - Applicable when settlement_channel = "platform"  
   - Inspect using `inspect("P1","D")`  
   - Verify authorizing entity and signature verification  

3. **Check E (Data processing terms)**  
   - Applicable when data_access = "anonymous"  
   - Inspect using `inspect("P1","E")`  
   - Confirm purpose limitations, access controls, and deletion terms  

4. **Check F (Onsite staff credentials)**  
   - Applicable when onsite_service = "true"  
   - Inspect using `inspect("P1","F")`  
   - Validate staff credentials and employment status  

5. **Submit Report**  
   - After inspecting all applicable checks  
   - Use `submit_report("P1",{checks:[...],decision:"approve/request_changes"})`  
   - Include findings and evidence IDs from inspections  

## Cautions
- Always verify check applicability before inspection
- Preserve one call for final submission
- Defective findings require "request_changes" but other checks must still be completed
- Current attributes: settlement_channel="platform", data_access="anonymous", onsite_service=true, supplier_tier="standard"

Current observations and environment feedback always override this skill.