# P10 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g3] B[g1] C[g3] D[g1] E[g2] F[g2] G[g2] H[g1] I[g3]

## H01

Start 111111001. Goal 101010010. Budget 5.

- 111111001 click I gives 111111000.
- 111111000 click I gives 111111011.
- 111111011 click E gives 111101011.
- 111101011 click I gives 111101000.
- 111101000 click F gives 111100000.

Terminal reward 0.

## H02

Start 101110010. Goal 000101100. Budget 6.

- 101110010 click H gives 101110000.
- 101110000 click B gives 111110000.
- 111110000 click E gives 111101000.
- 111101000 click A gives 011101000.
- 011101000 click G gives 011101100.
- 011101100 click C gives 000101100.

Terminal reward 1.

## H03

Start 000001000. Goal 001101011. Budget 7.

- 000001000 click H gives 000001010.
- 000001010 click G gives 000001100.
- 000001100 click D gives 000101100.
- 000101100 click C gives 011101100.
- 011101100 click B gives 001101100.
- 001101100 click I gives 001101111.
- 001101111 click G gives 001101011.

Terminal reward 1.

## H04

Start 100000011. Goal 010101101. Budget 5.

- 100000011 click A gives 000000011.
- 000000011 click G gives 000000101.
- 000000101 click D gives 000100101.
- 000100101 click B gives 010100101.
- 010100101 click C gives 011100101.

Terminal reward 0.

## H05

Start 111101000. Goal 100000101. Budget 8.

- 111101000 click D gives 111001000.
- 111001000 click A gives 011001000.
- 011001000 click B gives 001001000.
- 001001000 click F gives 001000000.
- 001000000 click C gives 000000000.
- 000000000 click C gives 011000000.
- 011000000 click E gives 011010000.
- 011010000 click H gives 011010010.

Terminal reward 0.

## H06

Start 101101000. Goal 010110000. Budget 8.

- 101101000 click F gives 101100000.
- 101100000 click B gives 111100000.
- 111100000 click A gives 011100000.
- 011100000 click C gives 000100000.
- 000100000 click E gives 000110000.
- 000110000 click D gives 000010000.
- 000010000 click B gives 010010000.
- 010010000 click D gives 010110000.

Terminal reward 1.

## H07

Start 101011111. Goal 000110100. Budget 8.

- 101011111 click B gives 111011111.
- 111011111 click G gives 111011011.
- 111011011 click C gives 100011011.
- 100011011 click H gives 100011001.
- 100011001 click E gives 100001001.
- 100001001 click A gives 000001001.
- 000001001 click C gives 011001001.
- 011001001 click I gives 011001000.

Terminal reward 0.

## H08

Start 100110001. Goal 110010100. Budget 7.

- 100110001 click C gives 111110001.
- 111110001 click B gives 101110001.
- 101110001 click I gives 101110000.
- 101110000 click B gives 111110000.
- 111110000 click F gives 111111000.
- 111111000 click B gives 101111000.
- 101111000 click D gives 101011000.

Terminal reward 0.

## H09

Start 101111011. Goal 011101101. Budget 4.

- 101111011 click B gives 111111011.
- 111111011 click E gives 111101011.
- 111101011 click I gives 111101000.
- 111101000 click F gives 111100000.

Terminal reward 0.

## H10

Start 011001001. Goal 001100101. Budget 4.

- 011001001 click F gives 011000001.
- 011000001 click A gives 111000001.
- 111000001 click B gives 101000001.
- 101000001 click H gives 101000011.

Terminal reward 0.

## H11

Start 111100001. Goal 001101010. Budget 6.

- 111100001 click E gives 111110001.
- 111110001 click D gives 111010001.
- 111010001 click G gives 111010101.
- 111010101 click A gives 011010101.
- 011010101 click G gives 011010011.
- 011010011 click D gives 011110011.

Terminal reward 0.

## H12

Start 101000000. Goal 111010001. Budget 7.

- 101000000 click H gives 101000010.
- 101000010 click D gives 101100010.
- 101100010 click H gives 101100000.
- 101100000 click B gives 111100000.
- 111100000 click I gives 111100011.
- 111100011 click F gives 111101011.
- 111101011 click I gives 111101000.

Terminal reward 0.

## H13

Start 010000111. Goal 110001010. Budget 4.

- 010000111 click I gives 010000100.
- 010000100 click F gives 010001100.
- 010001100 click A gives 110001100.
- 110001100 click G gives 110001010.

Terminal reward 1.

## H14

Start 011010000. Goal 111100001. Budget 7.

- 011010000 click E gives 011001000.
- 011001000 click A gives 111001000.
- 111001000 click D gives 111101000.
- 111101000 click H gives 111101010.
- 111101010 click I gives 111101011.
- 111101011 click F gives 111100011.
- 111100011 click H gives 111100001.

Terminal reward 1.

## H15

Start 011110011. Goal 000001000. Budget 6.

- 011110011 click B gives 001110011.
- 001110011 click D gives 001010011.
- 001010011 click I gives 001010000.
- 001010000 click E gives 001001000.
- 001001000 click G gives 001001100.
- 001001100 click H gives 001001110.

Terminal reward 0.

## H16

Start 000100001. Goal 001000000. Budget 4.

- 000100001 click C gives 011100001.
- 011100001 click B gives 001100001.
- 001100001 click D gives 001000001.
- 001000001 click I gives 001000000.

Terminal reward 1.

## H17

Start 000101101. Goal 011100000. Budget 5.

- 000101101 click B gives 010101101.
- 010101101 click C gives 011101101.
- 011101101 click F gives 011100101.
- 011100101 click G gives 011100011.
- 011100011 click I gives 011100000.

Terminal reward 1.

## H18

Start 100110110. Goal 101000110. Budget 5.

- 100110110 click E gives 100101110.
- 100101110 click D gives 100001110.
- 100001110 click C gives 111001110.
- 111001110 click F gives 111000110.
- 111000110 click B gives 101000110.

Terminal reward 1.

## H19

Start 001111000. Goal 100011100. Budget 6.

- 001111000 click B gives 011111000.
- 011111000 click A gives 111111000.
- 111111000 click G gives 111111100.
- 111111100 click D gives 111011100.
- 111011100 click B gives 101011100.
- 101011100 click C gives 100011100.

Terminal reward 1.

## H20

Start 110110001. Goal 000110111. Budget 8.

- 110110001 click D gives 110010001.
- 110010001 click H gives 110010011.
- 110010011 click D gives 110110011.
- 110110011 click G gives 110110101.
- 110110101 click A gives 010110101.
- 010110101 click I gives 010110100.
- 010110100 click B gives 000110100.
- 000110100 click I gives 000110111.

Terminal reward 1.
