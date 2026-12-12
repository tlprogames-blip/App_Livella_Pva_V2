# Geoide EGM96 (APK 2.2)

`egm96-1grado.bin`: ondulazione del geoide EGM96 (quanto il livello del mare sta sopra l’ellissoide WGS84 del GPS),
una griglia di 1° × 1°: 181 righe (latitudine da +90 a −90) × 360 colonne (longitudine da 0 a 359 verso est),
un byte con segno per punto, in metri interi. In tutto 65 160 byte.

Ricavata dalla griglia a 15′ del modello EGM96 (dati pubblici della NGA, letti dal file di dati del pacchetto npm
`egm96-universal` 1.1.1, licenza MIT) prendendo un punto ogni 4 e arrotondando al metro.
In Italia, rispetto alla griglia a 15′, l’errore medio è di circa 0,5 m e il massimo di circa 2,6 m (Alpi):
molto meno dell’errore in quota del GPS di un telefono.

L’app fa: quota sul livello del mare = quota del GPS − ondulazione (interpolata fra i 4 punti vicini).
