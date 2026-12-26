

Ordered Decision Rules:
1. If (a) The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → label `@example/payments`
2. Else if (b) The path starts with `sdk/tests/` AND (c OR d OR e) (any depth directory is `generated`, `v2`, or `models`) → label `@example/quality`
3. Else if (c OR d OR e) AND (f) (any depth directory is `generated`, `v2`, or `models` AND filename ends with `.py`) → label `@example/quality`
4. Else if (f) filename ends with `.py` → label `@example/core`
5. Else default to `@example/core`
