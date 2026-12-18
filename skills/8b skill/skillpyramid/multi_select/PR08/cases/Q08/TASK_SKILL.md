# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by inspecting mandatory checks (A and B) and conditional checks (C-F) based on attributes, then submit findings and decision.

## Possible Strategies
1. Inspect mandatory checks A and B for entity identity and account ownership
2. Evaluate conditional checks based on settlement_channel, data_access, onsite_service, and supplier_tier
3. Submit report with findings and decision based on material consistency

## Retrieved Lessons
- Always inspect checks A and B regardless of attributes
- Check D applies when settlement_channel is platform
- Check E applies when data_access is personal
- Check F applies when onsite_service is true or supplier_tier is premium

## Execution Checklist
1. **Inspect Mandatory Checks**  
   - Call `inspect("P1", "A")` for entity identity verification  
   - Call `inspect("P1", "B")` for account ownership verification  

2. **Evaluate Conditional Checks**  
   - Since settlement_channel is platform: Call `inspect("P1", "D")` for platform payment authorization  
   - Since data_access is personal: Call `inspect("P1", "E")` for data processing terms  
   - Since supplier_tier is premium: Call `inspect("P1", "F")` for onsite staff credentials  

3. **Submit Report**  
   - Compile findings from all applicable checks with evidence IDs  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Decision: "approve" if all findings are consistent, "request_changes" if any defects found

## Cautions
- Always inspect checks A and B first as they are mandatory  
- Conditional checks depend on specific attribute combinations  
- Defective findings in conditional checks require "request_changes" but do not invalidate mandatory checks  
- Complete all applicable checks regardless of intermediate findings  
- Use exact check IDs (A-F) and matching finding codes from the tool's enum  

Current observations and environment feedback always override this skill.