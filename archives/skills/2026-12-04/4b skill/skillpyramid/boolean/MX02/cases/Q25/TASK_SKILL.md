# Email Priority Evaluation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first. The priority is determined by the first true condition in the sequence (a → b AND c → d, e, f → default).

## Possible Strategies
1. Check if service failure (a) is reported.  
2. If not, check if customer business is affected (b) and no workaround (c) are true.  
3. If not, check if deadline (d), executive (e), or urgent request (f) is present.  
4. If none of the above, use the default (P3).  

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Checks conditions in strict order (a → b AND c → d, e, f → default).  
- **MX-mx02-h08**: Uses shared atomic capability for condition sequence evaluation.  
- **MX-mx02-h14**: Delegates to evaluation sequence for prioritization.  

## Execution Checklist
- **Check Condition a (Service Failure)**:  
  - The email reports a service failure (confirmed in the body).  
  - Assign **P0** immediately.  

- **Check Condition b AND c (Customer Affected + No Workaround)**:  
  - Not applicable if a is true.  

- **Check Condition d, e, or f (Deadline, Executive, Urgent Request)**:  
  - Deadline (November 10 at 09:00) is stated.  
  - Sender is not an executive (Project Specialist).  
  - No explicit urgent request (sender asks to follow usual schedule).  
  - Not applicable if a is true.  

- **Default (P3)**:  
  - Not applicable if a is true.  

## Cautions
- Conditions must be evaluated in exact order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when all three conditions are false.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated.  
- The email's deadline (d) is a strong factor but is overridden by a service failure (a).  

Current observations and environment feedback always override this skill.