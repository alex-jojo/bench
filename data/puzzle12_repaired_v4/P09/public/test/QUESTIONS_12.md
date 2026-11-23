# P09: 12 next-state prediction questions

Buttons with the same glyph share an unknown update rule.
Given the complete current board and a specified button, predict the complete board after clicking that button once.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
All cell changes belong to that one operation. Changed cells are not clicked again.
This question asks for one next state. It provides no goal board or exploration interface.
Read the nine cells in A B C D E F G H I order, left to right and top to bottom.
Submit exactly one JSON object, for example {"next_state":"000000000"}.
An optional string reason is allowed. Each question has one independent submission.

```text
A[g2]  B[g3]  C[g2]
D[g1]  E[g1]  F[g2]
G[g3]  H[g3]  I[g1]
```

## T01: click F

```text
1 1 0
1 0 1
0 1 1
```

## T02: click G

```text
0 1 1
1 0 0
0 1 0
```

## T03: click F

```text
0 1 1
1 1 0
1 0 0
```

## T04: click I

```text
0 1 1
1 1 1
0 1 1
```

## T05: click E

```text
0 1 1
0 0 1
1 0 0
```

## T06: click C

```text
0 0 0
1 0 1
0 1 0
```

## T07: click C

```text
1 0 1
1 1 1
0 0 1
```

## T08: click H

```text
1 0 0
0 1 1
1 1 1
```

## T09: click F

```text
1 1 1
1 0 0
0 1 0
```

## T10: click D

```text
1 1 0
1 0 1
1 0 0
```

## T11: click D

```text
1 0 1
0 1 1
0 1 1
```

## T12: click E

```text
0 0 1
0 1 1
1 1 0
```
