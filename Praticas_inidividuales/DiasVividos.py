from datetime import datetime
diaN = 17
mesN = 2
añoN = 2002
diaA = 25
mesA = 9
añoA = 2024
fechaActual = datetime.now()
print(fechaActual)
final = (añoA-añoN)*365
final = final+(mesA-mesN)*30
final = final+(diaA-diaN)
final = final%3
print(final)