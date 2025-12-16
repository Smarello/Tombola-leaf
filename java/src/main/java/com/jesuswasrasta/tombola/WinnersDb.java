package com.jesuswasrasta.tombola;

import javafx.util.Pair;

import java.util.*;

public class WinnersDb {
    //SMELL 💩 Primitive Obsession (for obsolete data structers, too... Using old Vector and Hastables)
    static Vector<Hashtable> vector = new Vector();

    public static void saveToDb(String result, Pair<Integer, Set<Integer>> value, String name, String lastName, String date) {
        //🪄 magic trick to simulate a non-testable dependency
        if (isJUnitTest()) {
            throw new ExternalDependencyException("You cannot save to DB in while unit testing! You have to get rid of this dependency :)");
        }
        //SMELL 💩 Switch Statements
        //SMELL 💩 Magic Strings ("Date: ", "Winner: ", ...)
        //SMELL 💩 Shotgun Surgery (eg. to change "W", "L" labels I need to modify different classes)
        Hashtable ht = new Hashtable();
        ht.put("Date: ", date);
        if (result == "W") {
            ht.put("Winner: ", name + " " + lastName);
        } else if (result == "L") {
            ht.put("Loser: ", name + " " + lastName);
        }
        if (value != null) {
            ht.put("Card: ", value);
        }
        vector.add(ht);
        //SMELL 💩 Dead Code
        //System.out.println("" + result + ", " + value + ", " + name + ", " + lastName + ", " + date + ", " + "");
        //System.out.println("Result saved to WinnersDb");
    }

    public static String getLastGame(String language) {
        if (isJUnitTest()) {
            throw new ExternalDependencyException("You cannot read from DB in while unit testing! You have to get rid of this dependency :)");
        }
        String message = "";
        String extracted = "";
        String date = "";
        String result = "";
        String card = "";
        boolean extractedFound = false;
        boolean winnerFound = false;
        boolean dateFound = false;

        for (Hashtable<Object, Object> ht : vector) {
            //SMELL 💩 Switch Statements
            //SMELL 💩 Magic Strings ("Date: ", "Winner: ", ...)
            if (ht.containsKey("Extracted: ") && !extractedFound) {
                //SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                if (language == "English") {
                    extracted = "Extracted: " + ht.get("Extracted: ").toString();
                }
                if (language == "Neapolitan") {
                    extracted = "Nummeri estratt': " + ht.get("Extracted: ").toString();
                }

                message += "" + extracted + "\r\n";
                extractedFound = true;
            }
        }

        for (Hashtable<Object, Object> ht : vector) {
            if (ht.containsKey("Date: ") && !dateFound) {
                //SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                if (language == "English") {
                    date = "Date: " + ht.get("Date: ").toString();
                }
                if (language == "Neapolitan") {
                    date = "Journo: " + ht.get("Date: ").toString();
                }

                message += "" + date + "\r\n";
                dateFound = true;
            }
        }

        for (Hashtable<Object, Object> ht : vector) {
            if (ht.containsKey("Winner: ") && !winnerFound) {
                //SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                if (language == "English") {
                    result = "Winner: " + ht.get("Winner: ").toString();
                }
                if (language == "Neapolitan") {
                    result = "O' vincitor: " + ht.get("Winner: ").toString();
                }

                if (ht.containsKey("Card: ")) {
                    //SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                    if (language == "English") {
                        card = "Card: " + ht.get("Card: ").toString();
                    }
                    if (language == "Neapolitan") {
                        card = "A' cartell: " + ht.get("Card: ").toString();
                    }

                    message += "" + card + "\r\n";
                }
                message += "" + result + "\r\n";
                winnerFound = true;
            }
            if (ht.containsKey("Loser: ")) {
                //SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                if (language == "English") {
                    result = "Loser: " + ht.get("Loser: ").toString();
                }
                if (language == "Neapolitan") {
                    result = "Ha perz: " + ht.get("Loser: ").toString();
                }

                message += "" + result + "\r\n";
            }
        }

        return message;
    }

    public static void saveGame(List<Integer> extracted) {
        if (isJUnitTest()) {
            throw new ExternalDependencyException("You cannot save to DB in while unit testing! You have to get rid of this dependency :)");
        } else {
            Hashtable ht = new Hashtable();
            ht.put("Extracted: ", extracted);
            vector.add(ht);
        }
    }

    /**
     * Just a 🪄 magic trick to simulate a non-testable dependency
     * @return true if the current thread is a JUnit test
     */
    private static boolean isJUnitTest() {
        StackTraceElement[] stackTrace = Thread.currentThread().getStackTrace();
        List<StackTraceElement> list = Arrays.asList(stackTrace);
        for (StackTraceElement element : list) {
            if (element.getClassName().startsWith("org.junit.")) {
                return true;
            }
        }
        return false;
    }

}
