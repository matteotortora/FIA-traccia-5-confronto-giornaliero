# Traccia 5 - Confronto giornaliero tra stazioni

Scrivere un programma Python per l'analisi dei dati di monitoraggio ambientale.

Il file di input è un CSV contenente misurazioni giornaliere relative a diverse stazioni di monitoraggio ambientale. I dati sono sintetici.

Ciascuna riga contiene le seguenti informazioni:

| Campo | Descrizione |
|---|---|
| `date` | Data (`YYYY-MM-DD`) |
| `station` | Identificativo della stazione |
| `temperature` | Temperatura (°C), una cifra decimale |
| `humidity` | Umidità relativa (%), intero |
| `pm10` | Concentrazione di PM10 (µg/m³), intero |
| `rainfall` | Precipitazioni giornaliere (mm), una cifra decimale |

Per ogni coppia stazione-data è presente una sola misurazione. Non vi sono dati mancanti. Nella cartella `data` sono disponibili tre file di test, con rispettivamente 15, 300 e 36.500 misurazioni (intestazione esclusa).

## Elaborazioni richieste

Per ciascuna giornata calcolare:

1. La temperatura media tra tutte le stazioni.
2. La stazione che ha registrato la temperatura massima.
3. Il numero di stazioni con temperatura strettamente superiore alla media giornaliera.

Individuare inoltre la stazione che più frequentemente è risultata la più calda nelle giornate selezionate. In caso di parità nella temperatura massima giornaliera, attribuire la giornata a una sola stazione, secondo la regola di parità indicata sotto.

## Interfaccia utente

Il programma deve:

- Richiedere il percorso del file di input e leggere i dati.
- Consentire di specificare una data iniziale e una data finale (formato `YYYY-MM-DD`). Entrambi gli estremi sono inclusi. Se una data non viene specificata, non applicare il relativo limite; se entrambe sono omesse, analizzare tutti i dati.
- Visualizzare a terminale le statistiche e il risultato globale richiesto dalla traccia.
- Richiedere il percorso del file di output e salvare le statistiche in formato CSV, con intestazione e una riga per giornata. Il risultato globale deve essere visualizzato a terminale e non va inserito nel CSV.

Se non vi sono misurazioni nell'intervallo selezionato, segnalarlo e terminare senza errori, senza scrivere il file di output. Si assumano input validi (compresi i percorsi e le date specificate). In caso di parità tra stazioni, scegliere quella con identificativo alfabeticamente precedente. Riportare i valori decimali con due cifre decimali in output; non arrotondare le statistiche intermedie. I risultati possono essere riportati in qualsiasi ordine.

## Linee guida per lo svolgimento

- Uno studente sviluppa l'interfaccia utente (`main.py`), inclusa la lettura, la selezione dei dati e la scrittura dei risultati. L'altro sviluppa le funzioni di elaborazione (`analysis.py`). Quest'ultimo modulo non deve interagire con l'utente né leggere o scrivere file.
- Prima di iniziare, concordare le funzioni, i parametri, le strutture dati e i valori restituiti. Riportare brevemente l'interfaccia concordata nel README del fork (un solo studente si occupi della modifica).
- Utilizzare esclusivamente Python e la sua libreria standard. Non è consentito utilizzare NumPy, Pandas, Matplotlib o altre librerie esterne.
- Effettuare un fork per coppia, aggiungere il secondo studente come collaboratore e clonare il fork su entrambi i computer. Sviluppare su due branch distinti, `interface` e `computation`, effettuando commit e push progressivi da parte di entrambi.
- Verificare separatamente le due componenti, anche con semplici dati di prova. Integrare i branch in `main`, verificare il programma completo e fare il push di `main`.
- Al termine delle due ore, aprire una pull request dal `main` del fork verso il `main` del repository del docente. Non effettuare il merge della pull request. Non modificare il branch consegnato dopo la scadenza.

È preferibile consegnare un programma eseguibile che implementa solo parte delle funzionalità richieste, piuttosto che un programma completo ma non funzionante.

## Esempio di risultato

Analizzando l’intero file `data/test_small.csv`, il file di output deve contenere le seguenti informazioni (l’ordine delle righe non è vincolante):

```csv
date,mean_temperature,hottest_station,above_mean
2026-10-01,19.33,S01,2
2026-10-02,20.67,S01,2
2026-10-03,21.00,S02,2
2026-10-04,20.67,S01,2
2026-10-05,19.67,S03,1
```

Risultato globale a terminale: **Stazione più frequentemente più calda: S01**.

## Estensione facoltativa

Calcolare anche la differenza tra temperatura massima e minima per ciascuna giornata.


## Componenti: DAVIDE ROSSI (`main.py`, branch `interface`), EMANUELE PANICO (`analysis.py`, branch `computation`).