# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of conditions, ensuring higher-priority conditions override lower ones.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Executive sender (e) takes precedence 
2. Urgent request (f) with deadline/business impact 
3. Critical failure with workaround status 
4. Deadline (d) 
5. Workaround availability (c) 
6. Default to P3

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Conditions must be checked in strict order with executive override (e) having highest priority
- **MX-mx01-h03**: Business impact (b) + deadline (d) + urgent request (f) = P0
- **MX-mx01-h04**: Deadline (d) alone is insufficient for P2 without urgency (f) or executive sender (e)

## Execution Checklist
1. **Check for executive sender (e)**: 
   - If true, assign **P0** immediately
2. **Check for urgent request (f)**: 
   - If true and paired with deadline (d) or business impact (b), assign **P0**
   - If true without those factors, assign **P2**
3. **Check for critical failure (a + b + c)**: 
   - If all true, assign **P0**
4. **Check for deadline (d)**: 
   - If true and no higher conditions apply, assign **P1**
5. **Check for workaround availability (c)**: 
   - If true and no higher conditions apply, assign **P2**
6. **Default**: 
   - If none of the above apply, assign **P3**

## Cautions
- Strictly follow evaluation order - lower conditions cannot override higher ones
- Verify sender role explicitly (e.g., "Chief Operating Officer" in this case)
- Deadline (d) alone is insufficient for P1 without higher conditions
- Workaround availability (c) does not negate urgency (f) when paired with business impact (b)

Current observations and environment feedback always override this skill.