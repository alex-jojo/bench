

**a** = Email reports service failure
**d** = Email states a deadline for work completion
**e** = Sender is an executive
**f** = Sender explicitly requests urgent action

## Condition Evaluation Order
1. **Condition 1 (P0):** (a AND b AND NOT c) — Service failure, business affected, and no workaround available.
2. **Condition 2 (P1):** (d AND f) — Deadline exists AND sender explicitly requests urgent action.
3. **Condition 3 (P2):** e — Sender is an executive.
4. **Default (P3):** If none of the above conditions are met.

## Logical Precedence
- AND operations take precedence over OR.
- Conditions are evaluated in strict sequence; the first true condition determines the priority.

## Fact Interpretation Rules
For fact f (urgent request): Only consider explicit language like 'urgent', 'immediate', or 'as soon as possible'. A request to follow usual schedule always makes f false, regardless of other factors.
