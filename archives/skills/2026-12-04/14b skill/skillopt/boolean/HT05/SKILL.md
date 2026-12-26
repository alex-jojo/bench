

## Condition Evaluation Order
Always evaluate conditions in the specified sequence: a → b → c → default. Use the first true condition to select the hotel, ignoring subsequent conditions.

## Time Comparison Rules
For 22:00 arrival cutoff: Treat 22:00 as inclusive (true) and any time before as false. For 09:00 meeting cutoff: Treat 08:59 as true and 09:00+ as false.

## Default Hotel Handling
Only use the default hotel when all three conditions (a, b, c) are explicitly false. Do not assume Qinglan Hotel as a fallback.

## Fact Mapping Guidance
Map each trip's facts to the six defined conditions (a-f) before evaluation. Ensure each condition uses unique facts as per the task structure.
