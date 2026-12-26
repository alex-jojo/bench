---
name: HT-ht10-h09
description: |
  **Skill:**
---

Define condition-to-hotel mapping for **b AND d** → **Yunbo Hotel**  

# Condition-to-Hotel Mapping for b AND d  

## Purpose  
Provide the specific rule that maps the combined condition **b = true AND d = true** to **Yunbo Hotel** for use in the ordered condition evaluation framework.  

## When to Use  
When the lead guest arrives by **train** (b = true) **and** arrives at or after **22:00** on the check-in date (d = true), this mapping applies.  

## Inputs / Expected Context  
- Trip itinerary details (arrival mode, check-in date/time, destination)  
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel  

## Workflow  
[reuse skill: condition-evaluation-logic | when: condition evaluation sequence | provides: hotel selection based on first true condition]  

## Verification  
Confirm that the condition **b AND d** is true and that **Yunbo Hotel** is selected as the first applicable hotel in the evaluation sequence.  

## Constraints / Guardrails  
- This skill only defines the **b AND d → Yunbo Hotel** mapping; the actual evaluation sequence is handled by the **condition-evaluation-logic** framework.  
- Conditions must be evaluated in the strict order: a → b → c → d → e → f.  

## Output  
A **Yunbo Hotel** selection when **b AND d** is true and no earlier condition in the sequence is satisfied.
