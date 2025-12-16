package com.jesuswasrasta.tombola;

import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;

import java.io.ByteArrayOutputStream;
import java.io.PrintStream;

import static java.time.Duration.ofSeconds;
import static org.junit.jupiter.api.Assertions.*;

public class TombolaManagerTest {

    @Test
    void testAddMethod() {
        // arrange
        TombolaManager tombolaManager = new TombolaManager();

        // act
        tombolaManager.add("Nando", 1, 0);

        // assert
        assertEquals(1, tombolaManager.players.size());
        assertEquals(1, tombolaManager.pcards.size());
    }

    @Test
    void pickTest() {
        TombolaManager tombolaManager = new TombolaManager();

        int number = tombolaManager.pick();

        assertTrue(number >= 1 && number <= 90);
    }

    @Test
    void pickTestAll90Numbers() {
        TombolaManager tombolaManager = new TombolaManager();

        for (int i = 1; i <= 90; i++) {
            int number = tombolaManager.pick();
            assertTrue(number >= 1 && number <= 90);
        }

        tombolaManager.extractedNumbers();
    }

    @Test
    public void testExtractedNumbers() {
        var tm = new TombolaManager();
        tm.add("player 1", 1, 0);
        tm.pick();

        //  extract the number from the string
        int expected = Integer.parseInt(tm.extractedNumbers().replace(";", "").replace(" ", ""));

        // assert that extracted numbers is within 1 and 90 (inclusive)
        assertTrue(expected >= 1 && expected <= 90);
    }

    @Test
    @Disabled
    void pickCanGoOver90() {
        //BUG! nando 20190916: if you try to pick more than 90 numbers, it goes into infinite loop
        assertTimeoutPreemptively(ofSeconds(3), () -> {
            TombolaManager tombolaManager = new TombolaManager();

            for (int i = 1; i <= 123; i++) {
                int number = tombolaManager.pick();
                assertTrue(number >= 1 && number <= 90);
            }

            tombolaManager.extractedNumbers();
        });
    }

    @Test
    @Disabled
    void addPlayer() {
        //You cannot test add() method, because of the random card generation...
        ByteArrayOutputStream stream = new ByteArrayOutputStream();
        PrintStream printStream = new PrintStream(stream);
        System.setOut(printStream);

        TombolaManager tombolaManager = new TombolaManager();
        tombolaManager.add("Nando", 1, 0);

        assertEquals("Player [Nando] card #1 -> 65; 67; 8; 9; 12 | 14; 16; 20; 54; 22 | 56; 57; 59; 61; 63 | ", stream.toString());
    }
}
