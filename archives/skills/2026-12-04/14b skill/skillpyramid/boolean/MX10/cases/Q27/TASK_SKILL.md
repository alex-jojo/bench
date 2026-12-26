# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failures, business impact, and executive communication patterns.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a) + business impact (b) + no workaround (c) are all true → P0
2. If not, check if deadline (d) + executive sender (e) or urgent request (f) are true → P1
3. Default to P3 if all conditions are false

## Retrieved Lessons
- **Hierarchical-Email-Priority-Framework**: Condition hierarchy (a+b+c > d+e+f > default P3) with explicit priority mappings
- **MX-mx10-h01**: Confirmed service failures and workaround availability determine base priority
- **MX-mx10-h06**: Service failure + business impact always triggers P0 regardless of other factors

## Execution Checklist
1. Confirm service failure (a) is true:  
   - "internal processing service has failed" ✅

2. Confirm business impact (b) is true:  
   - "customer has confirmed that their work is blocked" ✅

3. Confirm no workaround (c) is true:  
   - "no workaround available for this request" ✅

4. Since a+b+c are all true, assign **P0** priority directly  
   - Deadline (d) and executive sender (e) are irrelevant here  
   - "usual schedule" request negates urgent action (f) but doesn't affect P0 assignment

## Cautions
- The "usual schedule" request explicitly negates condition f even with deadlines
- Must strictly follow condition evaluation order (a+b+c first)
- Default P3 only applies when all higher conditions are false

Current observations and environment feedback always override this skill.