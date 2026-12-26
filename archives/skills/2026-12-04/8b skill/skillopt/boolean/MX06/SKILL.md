

## Condition Evaluation Priority
1. If service failure (a) → P0
2. If urgent request (f) → P0
3. If deadline (d) → P1
4. Default to P3

## Executive Identification Rule
Always verify sender's role in the email header for 'Chief Operating Officer' or equivalent executive titles

## Condition Evaluation
Always evaluate conditions in the specified order. Use the first true condition to determine the priority level.

## Fact Identification
Extract specific facts from email content (e.g., deadlines, urgent requests) to trigger corresponding priority rules.
