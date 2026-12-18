# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority based on service failure, business impact, deadlines, and sender role using organizational policies.

## Possible Strategies
1. Check for service failure (a) first
2. If no service failure, evaluate executive sender (e) for P0
3. If no executive sender, check for urgent request (f) for P0
4. If no urgent request, assess business impact (b) for P1
5. If business impact exists, check deadline (d) for P1
6. If no deadline, default to P2 or P3 based on remaining conditions

## Retrieved Lessons
- Use service failure (a) as primary trigger for P0
- Prioritize executive senders (e) for P0
- Check urgent requests (f) before business impact (b)
- Consider deadlines (d) and workaround availability (c) for P1/P2

## Execution Checklist
- [CHECK] Is there a service failure (a)? 
  - If yes → Assign **P0** and exit
- [CHECK] Is the sender an executive (e)? 
  - If yes → Assign **P0** and exit
- [CHECK] Is there an explicit urgent request (f)? 
  - If yes → Assign **P0** and exit
- [CHECK] Is the customer's business affected (b)? 
  - If yes → Assign **P1**
- [CHECK] Is there a stated deadline (d)? 
  - If yes → Assign **P1**
- [CHECK] Is there no workaround (c)? 
  - If yes → Assign **P0** (overrides previous conditions)
- [DEFAULT] If none apply → Assign **P2** if deadline (d) exists, else **P3**

## Cautions
- Conditions must be evaluated in exact order: a → e → f → b → d → c
- Avoid assuming missing facts; strictly follow observed email content
- Distinguish between deadline presence (d) and urgency (f)
- Workaround availability (c) only triggers P0 when business impact (b) is present

Current observations and environment feedback always override this skill.