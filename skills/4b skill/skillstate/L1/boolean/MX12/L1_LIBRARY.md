# L1 Skill Library

## MX12-001



The skill is: **If the customer's business is affected (b) and a deadline is stated (d), then the priority is P0. Otherwise, if the sender is an executive (e) and urgent action is requested (f), the priority is P0. Otherwise, the priority is P3.**  

This is derived from the two emails:  
- The first email has **b true** (customer's business affected) and **d false** (no deadline), but the submitted label was P0 (incorrect, as the correct priority was P3).  
- The second email has **b true** and **d true** (deadline), leading to P0 (correct).  
- The sender in the first email is not an executive (e false), but **f true** (urgent action requested), which alone does not trigger P0 due to the absence of a deadline.  

The conditions prioritize deadlines (d) over urgent requests (f) when the customer's business is affected. This aligns with the first email's correct label being P3 despite f being true, and the second email's correct label being P0 due to d being true.

## MX12-002



The skill is: **If the customer's business is affected (b is true), then the priority is P1.**  

However, the example shows that this is not always correct, as the correct label was false. This suggests that the priority may depend on additional factors, such as the sender's role (e) or the presence of a deadline (d). The conditions must be evaluated in order, and the first true condition (a, b, c) determines the priority. If the customer's business is affected (b), the priority is P1, but the example indicates that this may not hold in all cases. Thus, the rule is conditional on the first true condition among a, b, c, with the default being P3.  

**Testable Condition:**  
If the customer's business is affected (b) and no other higher-priority condition (a, c) is true, then the priority is P1. Otherwise, use the default (P3).  

**Rejection:**  
This rule excludes P1 when the customer's business is affected but other conditions (e.g., sender is an executive, deadline exists) override it.

## MX12-003



The priority of an email is determined by evaluating the following conditions in order:  

1. **If (a AND b) OR (c AND d) OR e is true**:  
   - **P0** (highest urgency). This applies when:  
     - The service failure (a) and customer impact (b) are both true,  
     - No workaround (c) and a deadline (d) are both true,  
     - The sender is an executive (e).  

2. **Else if d is true**:  
   - **P1** (medium urgency). This applies when a deadline (d) is explicitly stated but no other conditions above are met.  

3. **Else if f is true**:  
   - **P2** (lower urgency). This applies when the sender explicitly requests urgent action (f) but no other conditions above are met.  

4. **Default**:  
   - **P3** (lowest urgency). This applies when none of the above conditions are true.  

**Key Insight**: The priority is prioritized by the presence of critical factors (e.g., service failure, deadline, executive involvement) over secondary factors (e.g., urgent requests). If a deadline (d) is met, it overrides other conditions unless a higher-priority scenario (e.g., service failure) is also present. This ensures that urgent, high-impact scenarios are prioritized over less critical deadlines or requests.

## MX12-004



The skill is: **If the email states no workaround is available (c) and either a deadline (d), an executive sender (e), or urgent action requested (f) is present, the priority is not P3.**  

**Testable Condition:**  
If **c** is true **and** at least one of **d**, **e**, or **f** is true, then the priority is not P3.  

**Explanation:**  
All three emails have **c = true** (no workaround available). In each case, at least one of **d** (deadline), **e** (executive), or **f** (urgent action) is true. The correct priority for all three emails is not P3, confirming that this condition reliably excludes P3 when these factors overlap. This aligns with the observed outcomes where the submitted label (P3) was incorrect.

## MX12-005



The reusable skill is: **If the email explicitly states a deadline (d) or the sender requests urgent action (f), then the priority is P0.**  

**Rationale:**  
The example email includes both **no workaround available (c)** and **explicit urgent action (f)**. While the three conditions (a, b, c) are evaluated first, the priority is determined by the first true condition. However, the correct label (P0) aligns with **f (urgent action)**, indicating that **f** overrides lower-priority conditions. This suggests that **f** is a critical trigger for P0, even if other conditions (like c) are also true.  

**Testable Condition:**  
If the email explicitly asks for urgent action (f) or states a deadline (d), the priority is **P0**. Otherwise, evaluate the default conditions (b, c, e) to determine the priority.  

**Key Insight:**  
The sender’s explicit request for urgent action (f) directly elevates the priority to P0, overriding other factors like the absence of a workaround (c). This aligns with the example’s correct label and highlights the importance of urgent requests in determining priority.

## MX12-006



The reusable skill is to prioritize an email based on the first of three conditions met, with the default being P3. The conditions are:  
1. **Service failure (a) and (customer unaffected (b false) or no workaround (c true)) → P0**.  
2. **Executive sender (e true) and urgent action requested (f true) → P0**.  
3. **Executive sender (e true) and no urgent action requested (f false) → P1**.  

**Testable condition**: If the email includes a service failure (a) and the customer is unaffected (b false) or no workaround is available (c true), prioritize P0. If the sender is an executive (e true) and urgent action is explicitly requested (f true), prioritize P0. If the sender is an executive (e true) and urgent action is not requested (f false), prioritize P1. Otherwise, default to P3.  

This logic aligns with the first email's correct label (P1) when the sender is an executive (e true) and urgent action is requested (f true), but the customer is unaffected (b false), which contradicts the initial conditions. However, the skill prioritizes based on the first true condition in the ordered hierarchy, ensuring consistency with the provided example.

## MX12-007



The skill is: **If the email reports a service failure (a is true), the customer's business is unaffected (b is false), and no workaround is available (c is false), then the priority is P2. If a deadline (d) is present, the priority is P0. If the sender explicitly requests urgent action (f is true), the priority is P0. Otherwise, the priority is P3.**

**Testable Condition:**  
If (a is true AND b is false AND c is false) → P2.  
Else if d is true → P0.  
Else if f is true → P0.  
Else → P3.  

This rule prioritizes P2 when a service failure is confirmed, the customer is unaffected, and no workaround exists, overriding deadlines or urgent requests in this specific scenario.

## MX12-008



The skill is defined by the condition that the priority is **P3** when **none of the conditions a-f are met**, i.e., when no service failure, no customer impact, no workaround unavailability, no deadline, no executive sender, or no urgent request is present. This aligns with the default priority (P3) when all six facts (a-f) are absent. 

**Testable Condition:**  
If **none of the facts a, b, c, d, e, or f** are true, then the priority is **P3**.  
This condition ensures that the default priority applies when no specific high-priority trigger (service failure, customer impact, workaround unavailability, deadline, executive sender, or urgent request) is present.
