---
name: expansion-tool-selection-and-application-for-output-materialization
description: |
  Abstract Skill: Identify required outputs, select corresponding expansion tools, and validate results to materialize data
---

# Expansion Tool Selection and Application for Output Materialization

## Purpose  
Select and apply the appropriate expansion tool to generate required outputs by unlocking group data, ensuring deliverables are met with minimal processing steps  

## When to Use  
When the deliverable requires specific outputs like `account_expanded`, `period_expanded`, `store_expanded`, or `dictionary_attached` and the worksheet lacks them initially  

## Inputs / Expected Context  
- Required output explicitly specified in the work order  
- Starting stock containing exposed groups (e.g., `account_group`, `period_group`, `store_group`)  
- No pre-existing outputs matching the required deliverable  

## Workflow  
1. Identify the required output from the work order (e.g., `account_expanded`, `dictionary_attached`)  
2. Select the corresponding expansion tool:  
   - `expand_account` → `account_expanded`  
   - `expand_period` → `period_expanded`  
   - `expand_store` → `store_expanded`  
   - `load_dictionary` → `dictionary_attached`  
3. Apply the selected tool to unlock the required output  
4. Validate the deliverable by inspecting available outputs  

## Verification  
Confirm the required output is present in `available_outputs` after expansion  

## Constraints / Guardrails  
- Only use expansion tools that directly produce the required output  
- Avoid redundant expansions (e.g., expanding multiple groups when only one is needed)  
- Ensure the worksheet contains the exposed group required by the expansion tool  

## Output  
The required output (e.g., `account_expanded`, `dictionary_attached`) materialized on the worksheet, enabling publication
