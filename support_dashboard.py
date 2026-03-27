'''
Prosjektoppgave USN 2026bSupport dashboard
MORSE supportavdeling

Programmet leser inn Excel-fil & gjær analyser av supportdata
for uke 24.

Deloppgaver i koden:
a) Leser inn data fra Excel-fil
b) Finner antall henvendelser per ukedag og viser stolpediagram
c) Finner korteste og lengste samtale
d) Finner gjennomsnittlig samtaletid
e) Finner antall henvendelser per tidsrom og viser kakediagram
f) Regner ut NPS
'''

#%% Import av pakker

import pandas as pd
import matplotlib.pyplot as plt

#%% Del a - Leser inn Excel-filen

# Skriver navnet på Excel-filen.
filnavn = 'support_uke_24.xlsx'

# Leser inn hele Excel-filen
data = pd.read_excel(filnavn)

# Lagrer hver kolonne i egne variabler/arrayer
u_dag = data.iloc[:, 0]      # kolonne 1: ukedag
kl_slett = data.iloc[:, 1]   # kolonne 2: klokkeslett
varighet = data.iloc[:, 2]   # kolonne 3: varighet av samtale
score = data.iloc[:, 3]      # kolonne 4: kundetilfredshet

print('Excel-filen er lest inn.')
print()

#%% Del b - Antall henvendelser for hver ukedag

# Lager tellevariabler for hver dag
mandag = 0
tirsdag = 0
onsdag = 0
torsdag = 0
fredag = 0

# Går gjennom alle verdiene i kolonnen for ukedag
for dag in u_dag:
    
    # lower() tekst blir gjort om til småbokstaver.
    # programmet blir mer robust 
    # f eks "Mandag" eller "mandag" i filen.
    dag = str(dag).lower()
    
    if dag == 'mandag':
        mandag = mandag + 1
    elif dag == 'tirsdag':
        tirsdag = tirsdag + 1
    elif dag == 'onsdag':
        onsdag = onsdag + 1
    elif dag == 'torsdag':
        torsdag = torsdag + 1
    elif dag == 'fredag':
        fredag = fredag + 1

# Resultatene skrives på skjermen
print('Antall henvendelser per ukedag:')
print(f'Mandag: {mandag}')
print(f'Tirsdag: {tirsdag}')
print(f'Onsdag: {onsdag}')
print(f'Torsdag: {torsdag}')
print(f'Fredag: {fredag}')
print()

# Data til stolpediagrammet
ukedager = ['Mandag', 'Tirsdag', 'Onsdag', 'Torsdag', 'Fredag']
antall_henvendelser = [mandag, tirsdag, onsdag, torsdag, fredag]

# Lager stolpediagram
plt.close('all')
plt.figure(1, figsize=(10, 6))
plt.bar(ukedager, antall_henvendelser)

# Tittel og navn på aksene
plt.title('Antall henvendelser per ukedag')
plt.xlabel('Ukedag')
plt.ylabel('Antall henvendelser')
plt.grid(axis='y')
plt.show()

#%% Del c - Minste og lengste samtaletid

# Finner minste & største verdi i kolonnen varighet
minste_varighet = min(varighet)
storste_varighet = max(varighet)

# Svaret skrives til skjerm
print(f'Korteste samtale var {minste_varighet}.')
print(f'Lengste samtale var {storste_varighet}.')
print()

#%% Del d - Gjennomsnittlig samtaletid

# Summen av alle samtaletider regnes ut 
sum_varighet = sum(varighet)

# Antall samtaler regnes
antall_samtaler = len(varighet)

# Gjennomsnittet av samtalene 
gjennomsnitt_varighet = sum_varighet / antall_samtaler

# Resultatet kommer til skjerm
print(f'Gjennomsnittlig samtaletid var {gjennomsnitt_varighet:.2f}.')
print()

#%% Del e - Antall henvendelser i hvert tidsrom

# Tellevariabler for hvert tidsintervall
kl_08_10 = 0
kl_10_12 = 0
kl_12_14 = 0
kl_14_16 = 0

# Går gjennom alle klokkeslett
for tid in kl_slett:
    
    # Henter ut timen fra klokkeslettet
    # F eks 09:35 endres til 9
    time = tid.hour
    
    # Teller opp i riktig tidsintervall
    if 8 <= time < 10:
        kl_08_10 = kl_08_10 + 1
    elif 10 <= time < 12:
        kl_10_12 = kl_10_12 + 1
    elif 12 <= time < 14:
        kl_12_14 = kl_12_14 + 1
    elif 14 <= time < 16:
        kl_14_16 = kl_14_16 + 1

# Resultatene på skjerm
print('Antall henvendelser per tidsrom:')
print(f'08-10: {kl_08_10}')
print(f'10-12: {kl_10_12}')
print(f'12-14: {kl_12_14}')
print(f'14-16: {kl_14_16}')
print()

# Data til kakediagram
tidsrom = ['08-10', '10-12', '12-14', '14-16']
antall_tidsrom = [kl_08_10, kl_10_12, kl_12_14, kl_14_16]

# Lager kakediagram
plt.figure(2, figsize=(8, 8))
plt.pie(antall_tidsrom, labels=tidsrom, autopct='%.1f%%')
plt.title('Fordeling av henvendelser per tidsrom')
plt.show()

#%% Del f - Beregning av NPS

# Tar vekk tomme verdier i score-kolonnen
# Fordi en del kunder har ikke gitt tilbakemelding
gyldige_score = score.dropna()

# Lager tellevariabler
antall_positive = 0   # score 9-10
antall_noytrale = 0   # score 7-8
antall_negative = 0   # score 1-6

# Går gjennom alle score-verdier
for s in gyldige_score:
    
    if 1 <= s <= 6:
        antall_negative = antall_negative + 1
    elif 7 <= s <= 8:
        antall_noytrale = antall_noytrale + 1
    elif 9 <= s <= 10:
        antall_positive = antall_positive + 1

# Finner totalt antall svar
totalt_antall_svar = len(gyldige_score)

# Regner ut %positive og %negative
prosent_positive = 100 * antall_positive / totalt_antall_svar
prosent_negative = 100 * antall_negative / totalt_antall_svar

# NPS = % positive - % negative
NPS = prosent_positive - prosent_negative

# Resultatene til skjerm
print('Resultater for NPS:')
print(f'Antall negative svar: {antall_negative}')
print(f'Antall noeytrale svar: {antall_noytrale}')
print(f'Antall positive svar: {antall_positive}')
print(f'Totalt antall svar: {totalt_antall_svar}')
print(f'Prosent positive: {prosent_positive:.1f} %')
print(f'Prosent negative: {prosent_negative:.1f} %')
print(f'NPS = {NPS:.1f}')