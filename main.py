dati = input("fornire percorso del file csv: ")

import csv
import sys
from analysis import daily_statistics, most_frequent_hottest

righe = []
with open(dati) as csvfile:
    lettore = csv.DictReader(csvfile)
    for riga in lettore:
        righe.append(riga)
        riga["temperature"] = float(riga["temperature"])
        print (riga)

data_inizio = input("Data iniziale (YYYY-MM-DD, Premer Invio per nessun limite): ")
data_fine = input("Data finale (YYYY-MM-DD, Premere Invio per nessun limite): ")

misure = []
for riga in righe:
    ok_inizio = data_inizio == "" or riga["date"] >= data_inizio
    ok_fine = data_fine == "" or riga["date"] <= data_fine
    if ok_inizio and ok_fine:
        misure.append(riga)

print(len(misure))

if len(misure) == 0:
    sys.exit()

statistiche = daily_statistics(misure)
piu_calda = most_frequent_hottest(statistiche)

print()
print("date, mean_temperature, hottest_station, above_mean")
for giorno in statistiche:
    print(giorno["date"],
          f"{giorno['mean_temperature']:.2f}",
          giorno["hottest_station"],
          giorno["above_mean"])
print()
print("Stazione più frequentemente più calda:", piu_calda)

percorso_output = input("Percorso del file di output: ")

with open(percorso_output, "w", newline="") as csvfile:
    scrittore = csv.writer(csvfile)
    scrittore.writerow(["date", "mean_temperature", "hottest_station", "above_mean"])
    for giorno in statistiche:
        scrittore.writerow([giorno["date"],
                            f"{giorno['mean_temperature']:.2f}",
                            giorno["hottest_station"],
                            giorno["above_mean"]])

print("Risultati salvati in", percorso_output)

