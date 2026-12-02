# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
1. **Check for Critical Issues**: Evaluate if the email reports a service failure (a) with no workaround (c) or affects the customer's business (b). If true, prioritize as P0.
2. **Assess Urgency**: If no critical issues, check for deadlines (d) or urgent requests (f). A deadline with no urgent request triggers P1; an urgent request triggers P2.
3. **Default to Low Priority**: If none of the above apply, default to P3 unless an executive (e) is involved, which triggers P2.

## Retrieved Lessons
- **Condition Order Matters**: Always evaluate conditions in sequence (P0 > P1 > P2 > P3). 
- **Deadline and Urgency Interaction**: A deadline alone (d) only triggers P1 if there's no urgent request (f). Urgent requests (f) override deadlines.
- **Executive Sender Priority**: An executive sender (e) directly elevates priority to P2, regardless of other factors.

## Execution Checklist
- **Check Condition 1**: Is the email reporting a service failure (a) with no workaround (c) or affecting the customer's business (b)?  
  - If **true**, assign **P0**.  
  - If **false**, proceed to Condition 2.  
- **Check Condition 2**: Does the email include a deadline (d) without an urgent request (f)?  
  - If **true**, assign **P1**.  
  - If **false**, proceed to Condition 3.  
- **Check Condition 3**: Is the sender an executive (e) or does the email explicitly request urgent action (f)?  
  - If **true**, assign **P2**.  
  - If **false**, assign **P3** as the default.  

## Cautions
- **Avoid Overriding Conditions**: Ensure conditions are evaluated in strict order. A lower-priority condition (e.g., P1) cannot override a higher-priority one (e.g., P0).  
- **Urgent Requests Take Precedence**: Even if a deadline is far, an explicit urgent request (f) elevates priority to P2.  
- **Executive Senders**: An executive sender (e) directly triggers P2, regardless of other factors.  

Current observations and environment feedback always override this skill.