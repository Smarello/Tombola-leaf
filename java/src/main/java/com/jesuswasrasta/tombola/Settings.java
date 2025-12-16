package com.jesuswasrasta.tombola;


import java.time.LocalDate;
import java.time.format.DateTimeFormatter;

public class Settings {
    private static Configurations configurations = new Configurations();
    private static String dateFormatting;
    public String LastUpdate;

    public static Configurations getConfigurations() {
        return configurations;
    }

    //SMELL 💩 Inappropriate Intimacy (with DateManager)
    public static void setDateFormattingPattern(String dateFormatting) {
        Settings.dateFormatting = dateFormatting;
    }

    public void setLastUpdate(LocalDate now) {
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern(dateFormatting);
        this.LastUpdate = now.format(formatter);
    }
}
