import matplotlib.pyplot as plt
import pandas as pd
import matplotlib

data = pd.read_csv("atlanta_weather.csv")

plt.figure(figsize=(10, 5))

plt.plot(data['Month'], data['High'], label='High', linestyle='--', color='blue', marker='o')

plt.plot(data['Month'], data['Low'], label='Low', linestyle=':', color='green', marker='^')

max_temp = data['High'].max()

max_temp_month = data['Month'][data['High'].idxmax()]
plt.annotate('Highest of the year', xy=(max_temp_month,max_temp - 1), xytext = (max_temp_month, max_temp-14),
            arrowprops=dict(facecolor='red', shrink=0.05), ha = 'center')
plt.title('Atlanta-Monthly Temperature', fontsize=20)
plt.xlabel('Month', fontsize=16)
plt.ylabel('Temperature (Fahrenheit)', fontsize=16)

plt.legend(fontsize=20)
plt.savefig('atlanta_weather_plot.jpg')

plt.show()
































