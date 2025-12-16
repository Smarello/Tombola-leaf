package com.jesuswasrasta.tombola;

import java.util.List;

//SMELL 💩 Lazy Class (this class does a very small job)
//SMELL 💩 Alternative Classes with Different Interfaces (very similar to LastNumberPrinter)
public class NumberUtils {
    public static void getTotalNumbersExtracted(List<Integer> extracted, String language) {
        //SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
        if (language == "English") {
            System.out.println("Numbers extracted till now: " + extracted.size());
        }
        if (language == "Neapolitan") {
            System.out.println("Nummeri ca' so usciti: " + extracted.size());
        }
    }
}
