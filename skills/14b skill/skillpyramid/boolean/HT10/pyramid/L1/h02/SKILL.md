---
name: HT-ht10-h02
description: |
  **Skill:**
---

Select **Songting Hotel** when the lead guest's first meeting starts before 09:00 **and** it is their first visit to the city, using a shared condition-evaluation framework.  

# HT-HT10-H02 - Songting Hotel Selector  

## Purpose  
Determine if the lead guest's first meeting and first visit to the city qualify for **Songting Hotel** via a shared condition-evaluation framework.  

## When to Use  
- When evaluating hotel selection for a business trip.  
- When the lead guest's first meeting starts before 09:00 **and** it is their first visit to the city (condition `a AND e`).  

## Inputs / Expected Context  
- The specific condition `a AND e` (meeting starts before 09:00 **and** first visit to the city).  
- The hotel associated with the condition (Songting Hotel).  
- The full set of conditions (a-f) for fallback logic if the primary condition is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: `a AND e` | provides: hotel selection]  
   - Evaluate whether the combined condition `a AND e` is true.  
   - If true, select **Songting Hotel** and override other conditions.  
2. If the condition is false, defer to the next condition in the hierarchy or the default hotel selection.  

## Verification  
- Confirm the condition `a AND e` is true (e.g., **a** = meeting starts before 09:00, **e** = first visit to the city).  
- Validate that **Songting Hotel** is selected as the output.  

## Constraints / Guardrails  
- The condition `a AND e` must be evaluated in the correct order per task rules (e.g., **a** takes precedence over **d**).  
- This skill does not handle scenarios where multiple conditions are true or the condition is false.  

## Output  
- The specific hotel **Songting Hotel** when the combined condition `a AND e` is true.
