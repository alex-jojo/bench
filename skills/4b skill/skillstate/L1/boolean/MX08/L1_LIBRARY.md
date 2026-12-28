# L1 Skill Library

## MX08-001



**Skill:**  
If any of the conditions **a (service failure)**, **b (customer's business is affected)**, or **c (no workaround is available)** is true, then the priority is **P0**. If none of these are true, the priority is **not P0**.  

**Testable Condition:**  
If **a OR b OR c** is true, then the priority is **P0**. Otherwise, the priority is **not P0**.  

**Rationale:**  
The three emails all have **a, b, c** as false (no service failure, no customer impact, no workaround needed), and the correct priority is **not P0**. This suggests that **P0** is reserved for cases where **a, b, or c** is true. When these conditions are absent, the priority is determined by other factors (e.g., deadlines or executive requests), but in the given examples, those cases do not result in **P0**. Thus, the rule holds: **P0** is assigned only when **a, b, or c** is true.

## MX08-002



The skill is: **If the email satisfies any of the following conditions (a AND b), (c AND d), or (e AND f), then the priority is P0. Otherwise, the priority is P3.**  

**Explanation:**  
- **(a AND b)**: Service failure *and* customer's business is affected.  
- **(c AND d)**: No workaround available *and* a deadline is explicitly stated.  
- **(e AND f)**: Sender is an executive *and* the email explicitly requests urgent action.  

If none of these conditions are met, the default priority is **P3**. This rule aligns with the observed cases:  
- Emails with (e AND f) or (c AND d) are prioritized as **P0**.  
- Emails with no deadlines, no executive sender, and no urgent request are prioritized as **P3**.  

This testable condition ensures consistent prioritization based on the critical factors (service failure, customer impact, deadlines, and executive urgency).

## MX08-003



The skill is: **If the sender is an executive (e) and the email states a deadline (d), then the priority is P3. Otherwise, the priority is not P3.**  

This condition is derived from the three emails:  
- **Email 2** (correct P3) has **e = true** and **d = true**, matching the rule.  
- **Email 1** (correct P3 is false) has **e = false** and **d = true**, failing the rule.  
- **Email 3** (correct P3 is false) has **e = false** and **d = false**, failing the rule.  

The rule prioritizes executive sendership (e) and deadline (d) as critical factors for P3, aligning with the second email’s correct classification and rejecting the first and third emails’ P3 submissions. This condition is testable against new emails and avoids overgeneralizing from the provided examples.

## MX08-004



The priority of an email is determined by the presence of specific conditions. The key skill is: **If the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c), then the priority is P0.** This is because the combination of a service failure, customer impact, and no workaround directly triggers the highest urgency. 

**Testable Condition:**  
If (a is true) AND (b is true) AND (c is true), then the priority is P0.  
This rule applies when all three factors (service failure, customer impact, and no workaround) are present, overriding other factors like the sender's role (e) or deadlines (d). If any of these three conditions is false, the priority is determined by subsequent conditions (e.g., deadlines, executive requests). 

This rule aligns with the first email's correct label (P0) and ensures that critical failures with no resolution options are prioritized immediately.

## MX08-005



The skill is: **If the email contains a deadline (d), the sender is an executive (e), and the request is urgent (f), and the customer is not affected (b is false), then the priority is P1 if a workaround is available (c is false), and P0 if no workaround is available (c is true).**  

This rule captures the observed pattern where the presence of a workaround (c false) in a high-urgency, deadline-driven scenario with an unaffected customer leads to a moderate priority (P1), while the absence of a workaround (c true) escalates the priority to P0. The conditions are evaluated in order, prioritizing urgency, deadlines, and executive involvement, with the workaround status as a tiebreaker.

## MX08-006



The skill is: **If the customer's business is affected (b) and a workaround is available (NOT c), or the sender is an executive (e) and did not explicitly ask for urgent action (NOT f), then the priority is P2.**  

This condition captures the cases where either the customer's work is blocked but a workaround exists (b AND NOT c) or the sender is an executive but did not request urgent action (e AND NOT f), both of which lead to P2. The three conditions are evaluated in order: first, check for service failure (a) or deadline (d) for higher priorities (P0 or P1). If neither applies, the third condition (b AND NOT c OR e AND NOT f) determines P2, with the default being P3. This aligns with the observed labels in the examples.

## MX08-007



The reusable skill is: **If the email states a deadline (d) or explicitly asks for urgent action (f), prioritize as P0. Otherwise, default to P3.**

**Testable Condition:**  
If the email contains a stated deadline (d) or explicitly requests urgent/immediate action (f), then the priority is **P0**. If neither is present, the priority is **P3**.  

**Rationale:**  
- **P0** is triggered by deadlines (d) or explicit urgency (f), as seen in the second and third emails.  
- **P3** is the default when no deadline or urgent request is mentioned, even if the sender is an executive (e), as in the first email.  
- The presence of an executive (e) alone does not elevate the priority beyond P3 unless paired with d or f.  

This rule aligns with the examples and resolves the ambiguity in the problem's conditions by focusing on actionable urgency (d/f) over executive status (e) alone.
