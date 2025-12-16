# Workshop: Refactoring
Indicazioni su come condurre e facilitare questo workshop sul refactoring.  

## Setup
Lavoriamo a coppie o in mob programming.

## Come svolgere il kata
Un modo per svolgere il kata.  
Si consiglia il lavoro in pair programming o mob programming.

### Step 1: trova gli smell
Lascia del tempo alle coppie per guardare il codice e individuare gli smell.  
Ogni coppia annota gli smell che trova, mettendo dei commenti col nome dello smell lì dove pensa di averli individuati.  
Dopo un po' di tempo, si ferma il lavoro e si confrontano le annotazioni.
- Si discute su quali sono gli smell e dove si trovano.
- Si discute sui nomi dati agli smell.
- Si discute su come si potrebbero eliminare gli smell individuati.

In un branch separato ci sono tutti (o quasi) gli smell che ho individuato io.

### Step 2: scegli uno smell e correggilo
Esistono già dei test che verifichino il comportamento attuale del codice.  
Sono (volutamente) deboli, ma ci possono aiutare a verificare che il codice continui a funzionare come prima.
Se si vuole porre l'accento sui test, si può decidere di riscriverli, ampliarli e migliorarli.  
Se si vuole porre l'accento sul refactoring, si può decidere di accontentarsi dei test così come sono e procedere.

#### Step 2.1: facciamo un po' di pulizia
Partiamo con questi:

**Dispensables**:
- _Comments_
- _Duplicate Code_
- _Dead Code_

**Object-Orientation Abusers**:
- _Temporary Field_

Scegliamo uno smell e proviamo a correggerlo, uno alla volta, verificando che i test continuino a passare.  
Facciamo molti piccoli commit, uno per ogni smell corretto.  

A intervalli regolari si fanno piccole retrospective per discutere quanto fatto, confrontando soluzioni.  
Si discute inoltre potrebbe migliorare ulteriormente il codice, anche in modo da evitare di introdurre nuovi smell.

#### Step 2.2: facciamo un po' di chiarezza
Dopo aver fatto un po' di pulizia, facciamo chiarezza.
Iniziamo a dare nomi sensati alle cose, a liberarci di strutture dati e a introdurre oggetti.

Eliminiamo questi smell:

**Bloaters**:
- _Primitive Obsession_
- _Long Parameter List_
- _Data Clumps_
- _Long Method_
- _Large Class_

#### Step 2.3: verso la programmazione ad oggetti
Ora arrivano gli smell più difficili da eliminare, quelli che ci fanno capire che il codice non è orientato agli oggetti.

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
Elenco completo degli smell:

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


### Step 3: violazione di un principio





## Bug da scovare e correggere
Idee, da verificare...
- Ogni tanto la scritta "--- Tombola! ---" appare due volte, non so perché! :O
    - forse perché ci sono due vincitori?
- Non è gestito il caso in cui due persone fanno tombola con lo stesso numero (dovrebbero vincere entrambe)
- in genere partecipa al gioco anche chi estrae i numeri (il "croupier"); caso non gestito!
- che succede se istanzio il gioco indicando un numero di cartelle negativo?
- Il gioco può generare cartelle non formalmente valide (vedi CardGenerator)
- aggiungere un'altra lingua... :)