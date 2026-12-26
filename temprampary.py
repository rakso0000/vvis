import numpy as np
temps = np.loadtxt("temps_10days.txt", comments = "#")

mean_temps = np.mean(temps)
min_temps = np.min(temps)
max_temps = np.max(temps)
print(mean_temps, min_temps, max_temps)

hot_hours = np.sum(temps > 25)
cold_hours = np.sum(temps < 18)
print(hot_hours, cold_hours)

days = temps.reshape(10, 24)
daily_means = days.mean(axis = 1)
print(daily_means)

hottest_idx = np.argmax(temps)
day_num = hottest_idx//24 + 1
hour_num = hottest_idx % 24
print(day_num, hour_num)

httd = np.argmax(days, axis = 1)
for day, hour in enumerate(httd, start = 1):
    print(day, hour, days[day-1, hour])

std_temp = np.std(temps)
anomask = np.abs(temps - mean_temps) > 3 * std_temp
anomalies = temps[anomask]
print(len(anomalies), anomalies)
