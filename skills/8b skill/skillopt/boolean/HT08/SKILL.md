

## Condition Evaluation Order
Evaluate conditions in this strict order: a (meeting time) → b (intercity leg) → c (booking duration). The first true condition determines the hotel selection.

## Intercity Travel Mode
For condition b: train (including conventional/high-speed) = true; flight/bus/car = false.

## Arrival Time Rule
For condition d: arrival at or after 22:00 on check-in date is TRUE. Arrival before 22:00 is FALSE. This affects hotel selection when condition d is part of the evaluation.

## First Visit Rule
Condition e (first visit) is TRUE if the lead guest has never visited the destination. This status must be explicitly checked before condition f (trip size) in the evaluation sequence.
