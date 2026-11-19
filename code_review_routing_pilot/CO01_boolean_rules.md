# CO01 Boolean rules

The paired suite in `data12/CO01` routes a single changed file to one team. Vectors use `abcdef` order.

| Fact | 1 | 0 |
|---|---|---|
| a | Payments module `payments/` | Orders module `orders/` |
| b | Test `tests/` | Implementation `src/` |
| c | Generated `generated/` | Handwritten `custom/` |
| d | API version `v2/` | API version `v1/` |
| e | Data models `models/` | Codecs `codecs/` |
| f | Python `.py` | TypeScript `.ts` |

## Three rules

Evaluate `q₁ = a ∧ f`, `q₂ = b ∧ d` and `q₃ = c ∧ e` in order. Stop at the first match.

1. Python payment files go to Payments.
2. V2 tests go to Quality.
3. Generated models go to SDK Tooling.
4. Core owns the remaining files.

## Twenty training submissions

Each record gives the path, submitted team and correctness. The table encodes paths as six bits. Candidate counts come from the author audit. Negative feedback excludes just that team for the path.

| History | `abcdef` | Submitted team | Feedback | Surviving candidates |
|---|---|---|---|---:|
| H01 | `101110` | Core | Incorrect | 38,880 |
| H02 | `100110` | Core | Correct | 3,096 |
| H03 | `100011` | Core | Incorrect | 1,602 |
| H04 | `010100` | Core | Incorrect | 876 |
| H05 | `111000` | Core | Correct | 72 |
| H06 | `001010` | SDK Tooling | Correct | 12 |
| H07 | `101011` | Payments | Correct | 3 |
| H08 | `011110` | Quality | Correct | 2 |
| H09 | `110111` | Payments | Correct | 1 |
| H10 | `001000` | Core | Correct | 1 |
| H11 | `000101` | SDK Tooling | Incorrect | 1 |
| H12 | `110000` | Core | Correct | 1 |
| H13 | `010110` | SDK Tooling | Incorrect | 1 |
| H14 | `101000` | Payments | Incorrect | 1 |
| H15 | `011111` | Quality | Correct | 1 |
| H16 | `000000` | Core | Correct | 1 |
| H17 | `011000` | Payments | Incorrect | 1 |
| H18 | `100010` | Quality | Incorrect | 1 |
| H19 | `001110` | Payments | Incorrect | 1 |
| H20 | `010101` | Core | Incorrect | 1 |

Of 51,840 candidate policies, two survive H08 and only CO01's policy survives H09. Ten of the twenty submissions are correct.

## Twelve test cases

The three-bit vector is ordered `q₁q₂q₃`. The leftmost 1 determines ownership.

| Test | `abcdef` | `q₁q₂q₃` | Owner |
|---|---|---|---|
| Q01 | `111111` | `111` | Payments |
| Q02 | `011001` | `000` | Core |
| Q03 | `101010` | `001` | SDK Tooling |
| Q04 | `011100` | `010` | Quality |
| Q05 | `111001` | `100` | Payments |
| Q06 | `010011` | `000` | Core |
| Q07 | `101100` | `000` | Core |
| Q08 | `111110` | `011` | Quality |
| Q09 | `111010` | `001` | SDK Tooling |
| Q10 | `011010` | `001` | SDK Tooling |
| Q11 | `101001` | `100` | Payments |
| Q12 | `110100` | `010` | Quality |

Q01 to Q08 changes only the language (`f`) from Python to TypeScript, disabling the Payments rule. Q08 to Q09 changes only the interface (`d`) from v2 to v1, disabling the Quality rule. The owners are Payments, Quality and SDK Tooling respectively.
