# Workshop: Refactoring

Guidelines on how to conduct and facilitate this refactoring workshop.

## Setup
Work in pairs or mob programming.

## How to Conduct the Kata
One way to conduct the kata.  
Pair programming or mob programming is recommended.

### Step 1: Find the Smells
Give time to pairs to look at the code and identify the smells.  
Each pair writes down the smells they find, adding comments with the smell name where they think they've identified them.  
After some time, stop the work and compare the annotations.
- Discuss which smells there are and where they are located.
- Discuss the names given to the smells.
- Discuss how the identified smells could be eliminated.

In a separate branch, there are all (or almost all) the smells that I identified.

### Step 2: Choose a Smell and Fix It
There are already tests that verify the current behavior of the code.  
They are (intentionally) weak, but they can help us verify that the code continues to work as before.  
If you want to emphasize testing, you can decide to rewrite, expand, and improve them.  
If you want to emphasize refactoring, you can decide to accept the tests as they are and proceed.

#### Step 2.1: Let's Do Some Cleanup
Let's start with these:

**Dispensables**:
- _Comments_
- _Duplicate Code_
- _Dead Code_

**Object-Orientation Abusers**:
- _Temporary Field_

Choose a smell and try to fix it, one at a time, checking that the tests continue to pass.  
Make many small commits, one for each fixed smell.  

At regular intervals, have small retrospectives to discuss what was done, comparing solutions.  
Also discuss what could further improve the code, even to avoid introducing new smells.

#### Step 2.2: Let's Add Some Clarity
After doing some cleanup, let's add clarity.
Start giving meaningful names to things, get rid of data structures and introduce objects.

Eliminate these smells:

**Bloaters**:
- _Primitive Obsession_
- _Long Parameter List_
- _Data Clumps_
- _Long Method_
- _Large Class_

#### Step 2.3: Towards Object-Oriented Programming
Now come the most difficult smells to eliminate, those that make us understand that the code is not object-oriented.

**Object-Orientation Abusers**:
- _Switch Statements_
- _Temporary Field_
- _Refused Bequest_
- _Alternative Classes with Different Interfaces_

**Change Preventers**:
- _Divergent Change_
- _Shotgun Surgery_
- _Parallel Inheritance Hierarchies_
- _Feature Envy_
- _Inappropriate Intimacy_

**Dispensables**:
- _Speculative Generality_

**Couplers**:
- _Feature Envy_
- _Inappropriate Intimacy_
- _Message Chains_
- _Middle Man_



---
Complete list of smells:

**Bloaters**:
- _Long Method_
- _Large Class_
- _Primitive Obsession_
- _Long Parameter List_
- _Data Clumps_

**Object-Orientation Abusers**:
- _Switch Statements_
- _Temporary Field_
- _Refused Bequest_
- _Alternative Classes with Different Interfaces_

**Change Preventers**:
- _Divergent Change_
- _Shotgun Surgery_
- _Parallel Inheritance Hierarchies_
- _Feature Envy_
- _Inappropriate Intimacy_

**Dispensables**:
- _Comments_
- _Duplicate Code_
- _Lazy Class_
- _Data Class_
- _Dead Code_
- _Speculative Generality_

**Couplers**:
- _Feature Envy_
- _Inappropriate Intimacy_
- _Message Chains_
- _Middle Man_


### Step 3: Violation of a Principle




## Bugs to Find and Fix
Ideas to verify...
- Sometimes the "--- Tombola! ---" message appears twice, I don't know why! :O
    - maybe because there are two winners?
- The case where two people make tombola with the same number is not handled (both should win)
- Generally, the person extracting numbers (the "croupier") also participates in the game; case not handled!
- What happens if I instantiate the game indicating a negative number of cards?
- The game can generate cards that are not formally valid (see CardGenerator)
- Add another language... :)
