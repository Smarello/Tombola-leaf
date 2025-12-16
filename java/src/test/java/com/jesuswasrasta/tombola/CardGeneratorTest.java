package com.jesuswasrasta.tombola;

import org.junit.jupiter.api.Test;

import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class CardGeneratorTest {

    @Test
    void generate() {
        Set<Integer> card = CardGenerator.generate(15);

        assertEquals(15, card.size());
    }
}