# P08 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g3] B[g1] C[g2] D[g2] E[g1] F[g3] G[g2] H[g3] I[g1]

## H01

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click F gives 110101101.
- 110101101 click A gives 000101101.
- 000101101 click C gives 001101101.
- 001101101 click I gives 001101100.

Terminal reward 1.

## H02

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click A gives 000100101.
- 000100101 click C gives 001100101.
- 001100101 click F gives 001101101.
- 001101101 click I gives 001101100.

Terminal reward 1.

## H03

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click G gives 110100001.
- 110100001 click F gives 110101001.
- 110101001 click A gives 000101001.
- 000101001 click C gives 001101001.
- 001101001 click G gives 001101101.
- 001101101 click I gives 001101100.

Terminal reward 1.

## H04

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click A gives 000100101.
- 000100101 click F gives 000101101.
- 000101101 click E gives 000111111.
- 000111111 click C gives 001111111.
- 001111111 click E gives 001101111.
- 001101111 click H gives 001101100.

Terminal reward 1.

## H05

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click F gives 110101101.
- 110101101 click E gives 110111111.
- 110111111 click E gives 110101111.
- 110101111 click D gives 110001111.
- 110001111 click H gives 110001100.
- 110001100 click C gives 111001100.
- 111001100 click A gives 001001100.
- 001001100 click D gives 001101100.

Terminal reward 1.

## H06

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click F gives 110101101.
- 110101101 click A gives 000101101.
- 000101101 click I gives 000101100.
- 000101100 click C gives 001101100.

Terminal reward 1.

## H07

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click A gives 000100101.
- 000100101 click F gives 000101101.
- 000101101 click C gives 001101101.
- 001101101 click I gives 001101100.

Terminal reward 1.

## H08

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click D gives 110000101.
- 110000101 click A gives 000000101.
- 000000101 click C gives 001000101.
- 001000101 click D gives 001100101.
- 001100101 click F gives 001101101.
- 001101101 click I gives 001101100.

Terminal reward 1.

## H09

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click G gives 110100001.
- 110100001 click I gives 110100000.
- 110100000 click C gives 111100000.
- 111100000 click F gives 111101000.
- 111101000 click A gives 001101000.
- 001101000 click G gives 001101100.

Terminal reward 1.

## H10

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click G gives 110100001.
- 110100001 click A gives 000100001.
- 000100001 click F gives 000101001.
- 000101001 click C gives 001101001.
- 001101001 click F gives 001100001.
- 001100001 click G gives 001100101.
- 001100101 click F gives 001101101.
- 001101101 click I gives 001101100.

Terminal reward 1.

## H11

Start 110100101. Goal 001101100. Budget 4.

- 110100101 click F gives 110101101.
- 110101101 click A gives 000101101.
- 000101101 click I gives 000101100.
- 000101100 click E gives 000111110.

Terminal reward 0.

## H12

Start 110100101. Goal 001101100. Budget 5.

- 110100101 click H gives 110100110.
- 110100110 click F gives 110101110.
- 110101110 click D gives 110001110.
- 110001110 click C gives 111001110.
- 111001110 click E gives 111011110.

Terminal reward 0.

## H13

Start 110100101. Goal 001101100. Budget 6.

- 110100101 click D gives 110000101.
- 110000101 click C gives 111000101.
- 111000101 click G gives 111000001.
- 111000001 click D gives 111100001.
- 111100001 click C gives 110100001.
- 110100001 click A gives 000100001.

Terminal reward 0.

## H14

Start 110100101. Goal 001101100. Budget 7.

- 110100101 click H gives 110100110.
- 110100110 click F gives 110101110.
- 110101110 click D gives 110001110.
- 110001110 click B gives 100011110.
- 100011110 click G gives 100011010.
- 100011010 click D gives 100111010.
- 100111010 click F gives 100110010.

Terminal reward 0.

## H15

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click G gives 110100001.
- 110100001 click C gives 111100001.
- 111100001 click A gives 001100001.
- 001100001 click B gives 011110001.
- 011110001 click C gives 010110001.
- 010110001 click G gives 010110101.
- 010110101 click F gives 010111101.
- 010111101 click B gives 000111101.

Terminal reward 0.

## H16

Start 110100101. Goal 001101100. Budget 4.

- 110100101 click F gives 110101101.
- 110101101 click H gives 110101110.
- 110101110 click I gives 110101111.
- 110101111 click B gives 100111111.

Terminal reward 0.

## H17

Start 110100101. Goal 001101100. Budget 5.

- 110100101 click D gives 110000101.
- 110000101 click H gives 110000110.
- 110000110 click F gives 110001110.
- 110001110 click H gives 110001100.
- 110001100 click B gives 100011100.

Terminal reward 0.

## H18

Start 110100101. Goal 001101100. Budget 6.

- 110100101 click A gives 000100101.
- 000100101 click H gives 000100110.
- 000100110 click G gives 000100010.
- 000100010 click A gives 100100010.
- 100100010 click D gives 100000010.
- 100000010 click A gives 000000010.

Terminal reward 0.

## H19

Start 110100101. Goal 001101100. Budget 7.

- 110100101 click A gives 000100101.
- 000100101 click C gives 001100101.
- 001100101 click D gives 001000101.
- 001000101 click F gives 001001101.
- 001001101 click H gives 001001110.
- 001001110 click F gives 001000110.
- 001000110 click I gives 001000111.

Terminal reward 0.

## H20

Start 110100101. Goal 001101100. Budget 8.

- 110100101 click D gives 110000101.
- 110000101 click C gives 111000101.
- 111000101 click A gives 001000101.
- 001000101 click D gives 001100101.
- 001100101 click G gives 001100001.
- 001100001 click C gives 000100001.
- 000100001 click F gives 000101001.
- 000101001 click D gives 000001001.

Terminal reward 0.
