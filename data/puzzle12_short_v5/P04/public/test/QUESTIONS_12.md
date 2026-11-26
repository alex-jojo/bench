# P04: 12 next-state prediction questions

Buttons with the same glyph share an unknown update rule.
Read the complete board from "before". Click the button named in "action" once and predict the complete resulting board.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
All cell changes belong to that one operation. Changed cells are not clicked again.
This question asks for one next state. It provides no goal board or exploration interface.
Read the nine cells in A B C D E F G H I order, left to right and top to bottom.
Return exactly one JSON object with the single key "next_state". Its value is a nine-character binary string, for example {"next_state":"000000000"}.
Each question has one independent submission.

```text
A[g3]  B[g2]  C[g3]
D[g1]  E[g3]  F[g2]
G[g1]  H[g2]  I[g1]
```

## T01: click E

```text
0 0 1
1 0 0
1 0 0
```

## T02: click B

```text
0 1 1
1 0 1
1 1 1
```

## T03: click H

```text
0 1 0
0 0 1
0 0 0
```

## T04: click C

```text
1 0 0
1 0 1
0 0 1
```

## T05: click I

```text
0 0 0
1 0 1
0 1 1
```

## T06: click E

```text
0 1 0
1 1 1
1 1 0
```

## T07: click C

```text
1 0 1
0 0 1
1 0 1
```

## T08: click B

```text
1 0 1
1 0 1
0 1 0
```

## T09: click A

```text
0 1 0
1 1 0
0 1 0
```

## T10: click F

```text
1 0 1
0 1 1
0 0 1
```

## T11: click G

```text
0 1 0
0 1 1
0 0 0
```

## T12: click H

```text
0 0 1
0 0 1
0 1 0
```
