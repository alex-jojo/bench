

## Priority Evaluation Rules
1. **Check for explicit urgency first**: If the sender explicitly requests urgent/immediate action (f = true), assign P0.
2. **Evaluate service impact conditions**: If (a = service failure AND b = business affected) OR (c = no workaround AND d = deadline stated), assign P1.
3. **Default to P2** if none of the above conditions are met, unless the email explicitly states normal operations with no deadlines (assign P3).

## Logical Operator Precedence
Treat AND operations as higher priority than OR. Evaluate nested expressions (X AND Y) OR Z by first resolving the AND clause.

## Urgency Signal Clarification
A request to 'follow the usual schedule' (f=false) overrides urgency signals like deadlines or blocked work, even if other conditions appear true.

## Urgency Precedence Rule
When **urgency request (f)** is true, it takes precedence over deadlines (d) and executive status (e) for P2 classification. This ensures urgent requests are prioritized regardless of other factors.
