

## Condition Evaluation Rules
1. Check for explicit urgency (f) first: If sender explicitly requests urgent/immediate action (regardless of other factors), assign P0.
2. If no urgency, check if (a AND d) OR (b AND e) → assign P1.
3. If no urgency, service failure, or business impact, check for no workaround (c) → assign P2.
4. Default to P3 if all conditions fail.

## Deadline Priority Rule
Always prioritize any stated deadline (d) over other conditions unless explicitly overridden by higher-priority conditions (a/f).
