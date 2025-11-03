total_rain = 0.0
total_wind = 0.0
count = 0

while True:
    line = input().strip()
    if line == "":
        continue

    parts = line.split()
    rain = float(parts[0])

    if rain == -1.0:
        break

    wind = float(parts[1])

    total_rain += rain
    total_wind += wind
    count += 1

if count > 0:
    avg_rain = total_rain / count
    avg_wind = total_wind / count
    severity = (avg_rain * 10.0) + avg_wind

    print(f"The average rain is {avg_rain:.1f} inches")
    print()
    print(f"The average wind is {avg_wind:.1f} mph")
    print()
    print(f"The weather severity for these {count} readings is:     {severity:.1f}")
