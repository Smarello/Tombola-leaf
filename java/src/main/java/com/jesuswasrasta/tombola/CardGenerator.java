package com.jesuswasrasta.tombola;

import java.util.*;

public class CardGenerator {

    //SMELL 💩 Speculative Generality (no needs to specify slots: Tombola cards have always 15 slot!)
    public static Set<Integer> generate(int slots) {
        /**
         * BUG: this method can generate not formally correct cards
         * Each card has 3 rows and 9 columns; every column is a ten (from 1..9, 10..19, etc.).
         * It can contain max 3 numbers per column.
         * E.g.: a card cannot contain {42,45,46,47}

         |        |       |       |       |       |       |       |       |       |       |
         |--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
         |        |   1   |   16  |   20  |       |   42  |       |       |       |   83  |
         |        |       |       |       |   38  |   45  |   53  |   62  |   78  |       |
         |        |   9   |       |       |       |   46  |       |   64  |   79  |   90  |
         There's no a 4th row to place this ----> | ~~47~~|

         *  This behavior is not enforced here.
         */

        Set<Integer> cardNum = new HashSet<>();

        //SMELL 💩 Magic Numbers
        while (cardNum.size() < slots) {
            int currentNumber = 1;

            //SMELL 💩 Duplicated Code (see TombolaManager)
            Random rr = new Random(Calendar.getInstance().getTimeInMillis());
            //BUG: the number 90 will never show...
            currentNumber = rr.nextInt(89) + 1;

            if (!cardNum.contains(currentNumber)){
                cardNum.add(currentNumber);
            }
        }

        return cardNum;
    }
}
