package com.jesuswasrasta.tombola;

import java.time.LocalDate;
import java.time.format.DateTimeFormatter;

//SMELL 💩 Inappropriate Intimacy (with Settings)
public class DateManager {
    private static String language;
    private static String formattingPattern;

    public static void setLanguage(String language) {
        DateManager.language = language;
    }

    public static String getDateFormattingPattern() {
        //SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
        if (language == "English") {
           formattingPattern = "MM/dd/yyyy";
        }
        if (language == "Neapolitan") {
            formattingPattern = "dd/MM/yyyy";
        }
        return formattingPattern;
    }

    public static String getFormattedDate(LocalDate date) {
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern(formattingPattern);
        return date.format(formatter);
    }
}
