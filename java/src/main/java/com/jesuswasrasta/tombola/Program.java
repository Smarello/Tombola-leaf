package com.jesuswasrasta.tombola;

import java.time.LocalDate;

public class Program {
    private static boolean notAWinner;

    private static Settings settings = new Settings();

    private static DateManager dateManager = new DateManager();

    public static void main(String[] args) {
        /*** CONFIGURATION ***/

        //SMELL 💩 Message Chains
        //VIOLATION 🚨 Law of Demeter (LoD)
        String language = settings.getConfigurations().getLanguage("ENG");
        //SMELL 💩 Inappropriate Intimacy (Settings with DateManager)
        dateManager.setLanguage(language);
        settings.setDateFormattingPattern(dateManager.getDateFormattingPattern());
        settings.setLastUpdate(LocalDate.now());
        System.out.println("Last settings update: " + settings.LastUpdate);


        /*** EXECUTION ***/
        //SMELL 💩 Name not meaningful
        TombolaManager tm = new TombolaManager();
        tm.setLanguage(language);

        tm.add("Gennaro Esposito", 3, 0);
        tm.add("Maria Addolorata", 2, 0);
        tm.add("Salvatore Varriale", 6, 0);
        tm.add("Masaniello Russo", 1, 0);

        do {
            tm.pick();
            notAWinner = !tm.isTombola();
        } while (notAWinner);

        tm.printResults();
    }
}
