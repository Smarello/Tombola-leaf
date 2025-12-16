# Tombola

This is a coding kata based on the Italian game of [Tombola](https://en.wikipedia.org/wiki/Tombola_(raffle)).

It serves as a base for different testing and refactoring exercises.  

Use it for:

* [Legacy code retreats](https://www.coderetreat.org/the-workshop/#other-forms-of-practice)
* Sensing code smells
* Learning and practicing refactoring techniques
* Learning and practicing testing techniques

Drop me a message if you need some hints in organizing a workshop 😉

## Roles

* _Croupier_: they govern the game, extracting tokens from the bag, announcing them to players, giving prizes.
* _Player_: they can own one or more cards for every single game.

## Artifacts

* _Table_: the big table with all the 90 numbers
* _Token_: the game token with number impressed; it is extracted by the _croupier_, one at time
* _Bag_: where tokens are stored and extracted from; _croupier_ places them on _table_ when extracted
* _Card_: a paper card with 15 random numbers; players must own at least one to play

## Rules

### Tombola cards

Every card is composed by 3 lines of numbers, 5 numbers per line, for a total of 15 numbers.

Here an example:

|        |       |       |       |       |       |       |       |       |       |
|--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
|        | 1     | 16    |       | 37    | 42    |       |       |       | 83    |
|        |       |       | 21    | 38    |       | 53    | 62    | 78    |       |
|        | 9     |       | 23    |       |       |       | 64    | 79    | 90    |


### Prizes

Assuming ~~striked numbers~~ have been extracted.

#### Ambo

Two numbers in a row: it's the smallest prize

|        |       |       |       |       |       |       |       |       |       |
|--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
|        | 1     | ~~16~~|       | ~~37~~| 42    |       |       |       | 83    |

#### Terno

Three numbers in a row:

|        |       |       |       |       |       |       |       |       |       |
|--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
|        | 1     | ~~16~~|       | ~~37~~| 42    |       |       |       | ~~83~~|


#### Quaterno

Four numbers in a row:

|        |       |       |       |       |       |       |       |       |       |
|--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
|        | ~~1~~ | ~~16~~|       | ~~37~~| 42    |       |       |       | ~~83~~|


#### Cinquina

Five numbers in a row:

|        |       |       |       |       |       |       |       |       |       |
|--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
|        | ~~1~~ | ~~16~~|       | ~~37~~| ~~42~~|       |       |       | ~~83~~|


#### Tombola

_Tombola_ is when you fill the entire card:

|        |       |       |       |       |       |       |       |       |       |
|--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
|        | ~~1~~ | ~~16~~|       | ~~37~~| ~~42~~|       |       |       | ~~83~~|
|        |       |       | ~~21~~| ~~38~~|       | ~~53~~| ~~62~~| ~~78~~|       |
|        | ~~9~~ |       | ~~23~~|       |       |       | ~~64~~| ~~79~~| ~~90~~|

## How to play

_Croupier_ owns the _tokens bag_ and the _big table_ with all the 90 numbers.  
_Players_ can buy one or more _cards_.  
At a turn, the _Croupier_ extracts a token from the bag, announce it and then place the token on the table.  
Players that reach a prize must tell it loud, e.g. telling "_Cinquina!_" when they fill a row.  
For every _Game_ there could be one or more prizes; you can go from only _tombola prize_, to having one or more prize for every _ambo_, _terno_, _quaterna_, _cinquina_.

### Bonus

You can avoid players to get more prizes using the same card line or the same card; e.g. if you made an _ambo_ on the first row of your card, you can't claim a _terno_ on the same line. You can claim other prizes on lines 2 and 3.  

## Running the Program

```bash
# Create and activate virtual environment (Windows)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run the program
python -m tombola.program

# Run tests
pytest -v
```
