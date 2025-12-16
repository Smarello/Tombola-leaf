package com.jesuswasrasta.tombola;

//SMELL 💩 Deprecated Library
import javafx.util.Pair;

import java.time.LocalDate;
import java.util.*;

//VIOLATION 🚨 Single Responsibility Principle (SRP)
//SMELL 💩 Large Class
//SMELL 💩 Divergent Change (this class changes in different ways for different reasons)
public class TombolaManager extends BoardGameManager {

    //SMELL 💩 Temporary Field
    private int currentNumber;

    //VIOLATION 🚨 Encapsulation (extracted)
    //SMELL 💩 Primitive Obsession
    public List<Integer> extracted = new ArrayList<>();

    //VIOLATION 🚨 Encapsulation (players)
    //SMELL 💩 Primitive Obsession
    public List<String> players = new ArrayList<>();

    //VIOLATION 🚨 Encapsulation (pcards)
    //SMELL 💩 Primitive Obsession
    Map<String, Pair<Integer, Set<Integer>>> pcards = new HashMap<>();

    //SMELL 💩 Primitive Obsession
    private boolean isTombola;

    //SMELL 💩 Dead Code
    private String andTheWinnerIs;

    //VIOLATION 🚨 Dependency Injection (SmorfiaHelper)
    private SmorfiaHelper smorfiaHelper = new SmorfiaHelper();


    //SMELL 💩 Long Method
    //SMELL 💩 Unused Parameter (tokens)
    @Override
    public void add(String player, int cards, int tokens) {
        players.add(player);

        for (int i = 0; i < cards; i++) {

            //SMELL 💩 Not-meaningful name (pair)
            //SMELL 💩 Magic Numbers
            Pair<Integer, Set<Integer>> pair = new Pair<>(i + 1, CardGenerator.generate(15));
            pcards.put(player, pair);

            //SMELL 💩 Primitive Obsession
            Iterator<Integer> iterator = pair.getValue().iterator();

            String card1 = "";
            //SMELL 💩 Magic Numbers
            int cardNum = 1;
            while (iterator.hasNext()) {
                card1 += iterator.next() + "; ";
                //SMELL 💩 Magic Numbers
                if (cardNum % 5 == 0) {
                    card1 = card1.substring(0, card1.length() - 2) + " | ";
                }
                cardNum++;
            }

            //SMELL 💩 Temporary Field
            String card = card1;

            printPlayerCard(player, (i + 1), card);
        }
    }

    //SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
    private void printPlayerCard(String p, int i, String card) {
        switch (language) {
            case "English" -> System.out.println("Player [" + p + "] card #" + (i + 1) + " -> " + card);
            case "Neapolitan" -> System.out.println("'Iucatore [" + p + "] cartella #" + (i + 1) + " -> " + card);
        }
    }

    @Override
    public int pick() {
        /**
         * BUG: if you call this method more thant 90 times, it goes to an infinite loop...
         */

        do {
            //VIOLATION 🚨 Don't Repeat Yourself (DRY)
            //SMELL 💩 Duplicated code (see CardGenerator)
            Random rr = new Random(Calendar.getInstance().getTimeInMillis());
            //SMELL 💩 Magic Numbers
            currentNumber = rr.nextInt(90) + 1;
            if (extracted.size() == 90) break;
        }
        while (extracted.contains(currentNumber));
        extracted.add(currentNumber);

        //SMELL 💩 Alternative Classes with Different Interfaces (see NumberUtils)
        LastNumberPrinter.print(currentNumber, language);

        //SMELL 💩 Non Testable Dependency (SmorfiaHelper)
        //VIOLATION 🚨 Dependency Injection
        //VIOLATION 🚨 Law of Demeter (LoD)
        smorfiaHelper.smorfia.getSmorfia(currentNumber, language);

        playerWins();

        //SMELL 💩 Temporary Field (a class member used only in this method)
        return currentNumber;
    }


    //SMELL 💩 Refused Bequest (this subclass uses only some of the methods inherited from its parent)
    @Override
    public void reward() {
        //There's no rewards for the Tombola game
    }

    //SMELL 💩 Long Method
    private boolean playerWins() {
        pcards.forEach((String key, Pair<Integer, Set<Integer>> value) -> {

            //SMELL 💩 Dead Code
            String card = "";
            int cardNum = 1;

            //SMELL 💩 Comments
            //tombola
            if (extracted.containsAll(value.getValue())) {
                isTombola = true;
                andTheWinnerIs = key;

                //SMELL 💩 Shotgun Surgery (many changes in different classe to add a new language)
                switch (language) {
                    case "English" -> System.out.println("--- Bingo! ---");
                    case "Neapolitan" -> System.out.println("--- Tombola! ---");
                }
                //SMELL 💩 Comments
                //System.out.println("The winner is: " + key);

                //SMELL 💩  START: Duplicated Code (see add() method)
                Iterator<Integer> iterator1 = value.getValue().iterator();

                String card1 = "";
                int cardNum1 = 1;
                while (iterator1.hasNext()) {
                    card1 += iterator1.next() + "; ";
                    if (cardNum1 % 5 == 0) {
                        card1 = card1.substring(0, card1.length() - 2) + " | ";
                    }
                    cardNum1++;
                }
                //SMELL 💩  END

                //SMELL 💩 Comments
                //System.out.println("With the card: " + card1);

                String name = key.split("\\s+")[0];
                String lastName = key.split("\\s+")[1];

                //VIOLATION 🚨 Dependency Inversion Principle (DIP)
                //SMELL 💩 Non Testable Dependency (WinnersDb)
                //SMELL 💩 Long Parameter List (saveToDb)
                //SMELL 💩 Data Clumps (identical group of variables)
                //SMELL 💩 Primitive Obsession ("W", means WINNER)
                WinnersDb.saveToDb("W", value, name, lastName, DateManager.getFormattedDate(LocalDate.now()));

                //SMELL 💩 Comments
                //SMELL 💩 this if in useless, it's always true!
                //Save losers
                if (isTombola) {
                    for (Map.Entry<String, Pair<Integer, Set<Integer>>> entry : pcards.entrySet()) {
                        String key1 = entry.getKey();
                        //SMELL 💩 Dead Code
                        Pair<Integer, Set<Integer>> value1 = entry.getValue();
                        if (key1 == key) continue;
                        String name1 = key1.split("\\s+")[0];
                        String lastName1 = key1.split("\\s+")[1];

                        //SMELL 💩 Non Testable Dependency (WinnersDb)
                        //SMELL 💩 Long Parameter List (saveToDb)
                        //SMELL 💩 Data Clumps (identical group of variables)
                        //SMELL 💩 Primitive Obsession ("L", means LOSER)
                        WinnersDb.saveToDb("L", null, name1, lastName1, DateManager.getFormattedDate(LocalDate.now()));
                    }
                }

                //SMELL 💩 Comments
                //Save extracted numbers
                WinnersDb.saveGame(extracted);
            }
        });
        return isTombola;
    }


    public boolean isTombola() {
        return isTombola;
    }

    //SMELL 💩 Method used only for tests
    public String extractedNumbers() {
        Collections.sort(extracted);

        //SMELL 💩 Alternative Classes with Different Interfaces (see LastNumberPrinter)
        NumberUtils.getTotalNumbersExtracted(extracted, language);

        String numbers = "";
        for (Integer number : extracted) {
            numbers += number + "; ";
        }

        System.out.println(numbers);

        return numbers;
    }

    public void printResults() {
        System.out.println(WinnersDb.getLastGame(language));
    }
}
