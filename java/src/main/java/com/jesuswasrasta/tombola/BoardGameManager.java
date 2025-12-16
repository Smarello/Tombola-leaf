package com.jesuswasrasta.tombola;

//SMELL 💩 Non-necessary abstraction (only 1 implementation)
public abstract class BoardGameManager {
    public String language = "English";

    abstract void add(String player, int cards, int tokens);

    abstract int pick();

    abstract void reward();

    //SMELL 💩 Public Setter
    public void setLanguage(String language) {
        this.language = language;
    }
}
