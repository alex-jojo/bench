---
name: promotion-condition-evaluation
description: |
  Abstract pattern for evaluating ordered logical conditions to select the first applicable promotion with a fallback default
---

# Promotion Condition Evaluation Pattern  

## Purpose  
Evaluate a sequence of logical conditions composed of factual predicates to determine the first applicable promotion, with a fallback to "No promotion" if all conditions fail.  

## When to Use  
When determining which promotion (e.g., "Double points," "Free shipping," "CNY 20 off") applies based on a set of ordered conditions composed of factual predicates (e.g., a AND b, c OR d).  

## Inputs / Expected Context  
- A set of six factual predicates (a-f) representing order attributes  
- Three ordered logical conditions composed of these facts (e.g., a AND b, c AND e, d OR f)  
- A default promotion ("No promotion") to apply if all conditions fail  

## Workflow  
1. Sequentially evaluate the three ordered logical conditions in their specified order  
2. For each condition:  
   a. Check if all component facts are true (using AND) or any component fact is true (using OR)  
   b. If condition is true, apply the associated promotion (e.g., "Free shipping")  
3. If none of the three conditions are true, apply the default "No promotion"  

## Verification  
Confirm that the first true condition was evaluated and its associated promotion applied, or that the default was used when all conditions failed.  

## Constraints / Guardrails  
- The order of conditions is critical - earlier conditions override later ones  
- Each condition must be explicitly defined as a logical combination of facts  
- The default only applies when all three conditions are explicitly false  

## Output  
The first applicable promotion label ("Double points," "Free shipping," "CNY 20 off") or "No promotion" if all conditions fail.
