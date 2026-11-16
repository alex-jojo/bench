# P01: 30 one-step prediction questions

# One-step state prediction

Cells with the same glyph share an update rule. Learn these rules from the recorded attempts.
You are given the entire current board and one button. Predict the entire board after clicking that button once.
All cell changes result from that one click. A changed cell does not trigger another click.
There is no goal board or exploration interface in this test, and you do not need to find a sequence of actions.

Read the cells from left to right and top to bottom in A B C D E F G H I order.
Submit one JSON object with a next_state string of nine 0/1 digits, for example {"next_state":"000000000"}.
You may include an optional string reason. Each question has one independent submission.
Submitting ends the question without revealing the correct answer or whether your prediction was correct.

```text
A[g2] B[g3] C[g1]
D[g2] E[g1] F[g3]
G[g3] H[g2] I[g1]
```

## T01: Click C

```text
0 1 0
1 1 0
0 0 0
```

## T02: Click A

```text
0 0 0
1 0 0
0 1 1
```

## T03: Click G

```text
1 0 0
0 0 1
1 0 1
```

## T04: Click F

```text
1 1 0
0 0 1
1 1 0
```

## T05: Click B

```text
1 0 1
1 0 0
0 1 0
```

## T06: Click A

```text
1 1 1
0 1 0
0 1 0
```

## T07: Click H

```text
1 0 0
1 0 0
1 1 0
```

## T08: Click B

```text
1 1 0
1 0 1
0 0 0
```

## T09: Click D

```text
0 0 1
0 1 1
0 1 1
```

## T10: Click E

```text
1 1 1
0 0 0
1 1 1
```

## T11: Click I

```text
0 1 1
0 0 1
1 1 1
```

## T12: Click E

```text
1 0 0
0 1 1
0 1 1
```

## T13: Click F

```text
1 1 1
1 1 0
1 0 0
```

## T14: Click H

```text
0 1 0
0 1 1
1 1 1
```

## T15: Click C

```text
1 0 1
0 1 1
1 1 0
```

## T16: Click G

```text
0 1 0
0 1 0
0 1 1
```

## T17: Click E

```text
0 0 0
1 1 0
1 1 0
```

## T18: Click I

```text
0 0 1
0 1 1
1 1 0
```

## T19: Click B

```text
0 0 0
0 0 1
1 0 1
```

## T20: Click D

```text
0 1 1
0 0 1
1 1 0
```

## T21: Click F

```text
0 1 1
0 1 1
1 0 1
```

## T22: Click E

```text
1 1 0
1 0 1
0 1 1
```

## T23: Click D

```text
0 0 0
1 0 1
1 1 1
```

## T24: Click C

```text
1 1 0
1 0 1
0 0 1
```

## T25: Click F

```text
1 0 1
1 0 0
0 1 1
```

## T26: Click G

```text
0 1 1
0 1 1
1 1 0
```

## T27: Click H

```text
0 1 1
0 1 1
1 0 0
```

## T28: Click D

```text
0 0 1
1 1 0
0 1 0
```

## T29: Click A

```text
0 1 1
1 0 1
0 1 1
```

## T30: Click I

```text
0 1 0
1 0 0
0 0 1
```
