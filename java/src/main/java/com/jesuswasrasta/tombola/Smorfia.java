package com.jesuswasrasta.tombola;

import javafx.util.Pair;

import java.util.ArrayList;
import java.util.Hashtable;
import java.util.List;

//SMELL 💩 Data Class
public class Smorfia {
    //SMELL 💩 Primitive Obsession
    List<Pair<Integer, Hashtable<String, String>>> smorfia = new ArrayList<>();

    public void setSmorfia(int number, String language, String wayOfSaying) {
        Hashtable<String, String> ht = new Hashtable<>();
        ht.put(language, wayOfSaying);
        Pair<Integer, Hashtable<String, String>> pair = new Pair<>(number, ht);
        smorfia.add(pair);
    }

    public void getSmorfia(int currentNumber, String language) {
        for (var pair : smorfia) {
            if (pair.getKey() == currentNumber) {
                Hashtable<String, String> ht = pair.getValue();
                if (ht.containsKey(language)) {
                    System.out.println(ht.get(language));
                }
            }
        }
    }
}
