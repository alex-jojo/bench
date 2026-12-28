# L1 Skill Library

## MX10-001



The skill is to evaluate the email's content against three priority-assigning conditions in sequence:  
1. **If the email reports a service failure (a)**, assign **P0**.  
2. **If the customer's business is affected (b) and no workaround is available (c)**, assign **P0**.  
3. **If the sender is an executive (e), and a deadline (d) or workaround (c) is agreed, and the sender explicitly requests urgent action (f)**, assign **P0**.  

If none of these conditions are met, default to **P3**.  

**Key logic**:  
- **P0** is triggered by critical service issues, customer impact with no workaround, or executive-driven urgency.  
- **P3** applies when none of the high-priority triggers are present, such as when the service is normal, the customer is unaffected, and no deadline or urgent request is mentioned.  

**Counterexample**: In the provided email, the service is normal (a = false), the customer is unaffected (b = false), no workaround exists (c = true), but the sender is an executive (e = true) and explicitly requests a usual schedule (f = false). Since **(b AND c)** is false and **(d AND e AND f)** is false, the default **P3** applies.

## MX10-002



The revised skill must prioritize **deadlines (d)** and **urgent requests (f)** as overriding factors, even if they conflict with service failures (a) or customer impact (b). The original rule failed to account for these, leading to misclassifications. Here's the adjusted logic:

### **Target Label**: P0  
**Conditions**:  
1. **If** (a **and** c) **or** (d **or** f) → **P0** (highest urgency).  
2. **Else if** b → **P1** (customer impact).  
3. **Else if** c → **P2** (no workaround).  
4. **Else** → **P3** (default).  

### **Rationale**:  
- **Deadlines (d)** and **urgent requests (f)** override other factors (e.g., a service failure with no workaround but no deadline).  
- **Service failures (a)** with **no workaround (c)** are still P0, but **deadlines (d)** and **urgent requests (f)** now explicitly elevate priority.  
- **Customer impact (b)** remains mid-priority (P1), but only if not overridden by d/f.  
- **No workaround (c)** is P2 only if neither a nor d/f applies.  

### **Predicted Correctness**:  
- This rule aligns with cross-feedback cases where deadlines (d) or urgent requests (f) directly influenced the priority, resolving conflicts in the original rule.  
- It ensures P0 is assigned for service failures with no workaround, deadlines, or urgent requests, even if other conditions (like b) are absent.  

### **Key Adjustments**:  
- **Added d and f as explicit priority drivers** (P0) in the first condition.  
- **Ordered conditions to prioritize d/f over a/c/b/c**.  
- **Retained b and c as secondary factors** but only when not overridden.  

This revised rule addresses the feedback by explicitly incorporating deadlines and urgent requests as critical priority drivers.

## MX10-003



The revised skill correctly aligns with the observed data and cross-feedback examples. The priority is determined by the following conditions:  

**Target Label**: P0 (urgency/service failure)  
**Condition**:  
- **If (a AND b) OR (d AND f)** → **P0**  
- **Else if c** → **P2**  
- **Else** → **P3**  

**Predicted Correctness**:  
This rule assigns P0 to cases with service failure and customer impact (a AND b) or urgency/deadline (d AND f), resolves conflicts where urgency overrides customer impact, and aligns with cross-feedback cases where e does not override other conditions. It addresses inconsistencies in the original rule by removing e as a priority factor.  

**Key Revisions**:  
1. **Removed e as a priority factor**. Cross-feedback data confirms e does not override urgency/service failure.  
2. **Prioritize (d AND f) or (a AND b)** first, ensuring urgency/deadline takes precedence over customer impact.  
3. **No workaround (c)** is only applied when neither urgency/service failure nor e applies.  

**Uncertainty**:  
- The rule assumes (a AND b) and (d AND f) are mutually exclusive in cases where e is true, but cross-feedback data confirms e does not override these conditions.  
- The rule does not explicitly address cases where (d AND f) and c are both true, but the original rule’s structure (checking c after urgency/service failure) ensures this is handled.  

**Final Rule**:  
The priority is determined by:  
1. **Urgency/Deadline (d AND f)** or **Service Failure with Customer Impact (a AND b)** → **P0**.  
2. **No Workaround (c)** → **P2**.  
3. **Default** → **P3**.  

This rule is validated by the in_bucket and cross_feedback data, where it correctly assigns P0 to cases with (d AND f) or (a AND b), and P2 when c is true, aligning with the observed correctness.

## MX10-004



The revised skill is structured to prioritize urgency (f) first, followed by service failure (a), customer impact (b), and other factors. The target label is **P0**, determined by the highest priority condition. The conditions are evaluated in order:

1. **If the sender explicitly asks for urgent action (f)** → **P0** (highest priority).  
2. **If the sender is an executive (e), there is a stated deadline (d), and the customer's business is not affected (b is false)** → **P2**.  
3. **If the customer's business is affected (b is true)** → **P0**.  
4. **Default**: If none of the above, check for other factors (e.g., service failure, deadline, or executive status) and assign **P1** or **P3** based on remaining conditions.  

**Predicted Correctness**: The rule aligns with the feedback, prioritizing urgency (f) over deadlines (d) and customer impact (b). It resolves contradictions in cross-feedback examples by explicitly accounting for f as the overriding factor.  

**Key Uncertainty**: The rule leaves open cases where neither f nor b is true, requiring further refinement for ambiguous scenarios (e.g., no deadline, no urgency, and no customer impact).  

**Final Rule**:  
- **P0** if (f is true) OR (b is true).  
- **P2** if (e is true AND d is true AND b is false).  
- **P1** if (d is true OR e is true) AND no higher priority conditions apply.  
- **P3** otherwise.

## MX10-005



The revised skill prioritizes the following conditions in order:

1. **If the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c)** → **P0**.  
2. **If there is a stated deadline for completing the work (d)** → **P0**.  
3. **If the sender is an executive (e) or explicitly asks for urgent/immediate action (f)** → **P0**.  
4. **Default: P3**.  

**Target Label**: P0  
**Condition on Public Facts**:  
- **Deadline (d)** is the highest priority trigger for P0.  
- If no deadline, check if the sender is an executive (e) or the email explicitly requests urgent action (f).  
- If neither, check if the service failure (a), customer impact (b), and lack of workaround (c) are all true.  
- If none of the above, default to P3.  

**Predicted Correctness**:  
The conditions align with the in_bucket examples (e.g., deadlines and urgent requests trigger P0) but require clarification for cross_feedback cases where e or f alone do not suffice. The revised rule ensures deadlines override other factors, while executive requests or urgent actions are secondary triggers.  

**Key Insight**:  
Deadlines (d) are the primary driver for P0. If no deadline, executive status (e) or explicit urgency (f) may apply, but their priority is lower than service failures with business impact and no workaround. This resolves conflicts in cross_feedback examples by prioritizing deadlines and service-related issues over executive requests alone.

## MX10-006



The reusable skill is: **If the email reports a service failure (a) and the customer's business is affected (b), and a workaround is available (c is false), then the priority is P1.**  

**Testable Condition:**  
If **a** (service failure) is true, **b** (customer's business is affected) is true, and **c** (no workaround) is false, then the priority is **P1**.  

This rule applies when a service failure is confirmed, the customer's operations are blocked, and a workaround exists, which reduces urgency compared to scenarios with no workaround (c true) or deadlines (d true). The absence of a deadline and no executive involvement (e/f false) further supports a lower priority than P0.

## MX10-007



The skill is: **If the customer's business is affected (b) and there is no workaround available (c), then the priority is P2.**  

**Testable Condition:**  
If the email reports that the customer's business is affected (b) and no workaround is available (c), then the priority is P2. This rule applies when both conditions are true, as seen in the first and third emails, where the correct label is P2. The presence of additional factors (e.g., deadlines or executive sender) does not override this priority when b and c are true.

## MX10-008



The priority is determined by the following testable condition: **If the email reports a service failure (a), the priority is P0. If the customer's business is affected (b) or no workaround is available (c), the priority is P1. If a deadline (d) is stated, the priority is P1. Otherwise, the priority is P3.** 

This structure ensures that critical issues (service failure) are prioritized highest (P0), followed by urgent customer impact or no workaround (P1), and deadlines (P1). If none of these conditions apply, the default priority is P3. The conditions are evaluated in order, and the first applicable condition determines the priority. This aligns with the observed priorities in the provided examples.
