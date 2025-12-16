package com.jesuswasrasta.tombola;

public class Configurations {
    public String getLanguage(String code) {
        switch (code) {
            case "NEA" -> { return "Neapolitan";  }
            case "ENG" -> { return "English"; }
        }
        return null;
    }
}
