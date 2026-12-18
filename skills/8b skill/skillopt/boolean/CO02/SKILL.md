

Ordered decisions:
1. If a (payments directory) → @example/payments
2. Else if b (sdk/tests path) → @example/quality
3. Else if (c OR d OR e) (generated/v2/models) → @example/sdk-tooling
4. Else if f (filename ends with .py) → @example/quality
5. Else → @example/core

Dependencies: a = (path starts with 'sdk/src/payments/' OR 'sdk/tests/payments/') AND (directory immediately after 'sdk/src/' or 'sdk/tests/' is 'payments')
Dependencies: b = path starts with 'sdk/tests/'
