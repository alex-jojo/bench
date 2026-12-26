

Evaluate conditions in strict order: a → b → c → d. Use first true condition; if all false, apply default.

b is true for train (including high-speed), false for flight/car/coach.

For d: arrival at or after 22:00 on check-in date is true; earlier arrivals are false.

Only use default if all three conditions (a/b/c) are false.
