package com.jesuswasrasta.tombola;

//SMELL 💩 Lazy Class (this class does a very small job)
//SMELL 💩 Alternative Classes with Different Interfaces (very similar to NumberUtils)
public class LastNumberPrinter {
    public static void print(int currentNumber, String language) {
        //SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
        if (language == "English") {
            //SMELL 💩 Typo
            System.out.println("Number estracted: " + currentNumber);
        }
        if (language == "Neapolitan") {
            System.out.println("Nummero: " + currentNumber);
        }
    }
}
