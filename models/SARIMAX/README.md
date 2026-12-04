SARIMAX — это расширение модели SARIMA, которое дополнительно позволяет включать экзогенные переменные (внешние регрессоры) для повышения точности прогноза временных рядов .

🎯 Что делает
Сочетает в себе:

AR (авторегрессия): зависимость от прошлых значений ряда.
I (интегрирование): разности для приведения ряда к стационарности.
MA (скользящее среднее): зависимость от прошлых ошибок.
Сезонность: учет периодических колебаний.
X (экзогенные переменные): влияние внешних факторов (например, праздники, цены, погода).

⚙️ Основные параметры
Порядок задается кортежами order=(p, d, q) и seasonal_order=(P, D, Q, s) :
p / P: порядок AR (авторегрессии) и его сезонной части.
d / D: порядок разности (интегрирования) и сезонной разности.
q / Q: порядок MA (скользящего среднего) и его сезонной части.
s: период сезонности (например, 12 для месячных данных).
exog: массив внешних переменных (в statsmodels).

📊 Какие метрики считает
В summary() и атрибутах результатов обычно доступны:
Информационные критерии: AIC, BIC, HQIC (для сравнения моделей, меньше — лучше) .
Качество подгонки: Log Likelihood (лог-правдоподобие).
Ошибки: MAE (средняя абсолютная ошибка), MSE (среднеквадратичная ошибка) .
Тесты остатков: Ljung-Box (автокорреляция остатков), Jarque-Bera (нормальность).
Если нужно сравнить качество прогноза на тесте, метрики (RMSE, MAPE) обычно считают отдельно, сравнивая forecast с фактическими значениями.

* [Челябинск (CHEL)](https://github.com/GeoPlayerRu/electroprognosis/blob/main/SARIMAX/Копия_блокнота_SARIMAX_CHEL_ipynb_(3).ipynb)
* [Киров (KIROV)](https://github.com/GeoPlayerRu/electroprognosis/blob/main/SARIMAX/Копия_блокнота_SARIMAX_KYROV_ipynb_(2).ipynb)
* [Курган (kurgan)](https://github.com/GeoPlayerRu/electroprognosis/blob/main/SARIMAX/Копия_блокнота_SARIMAX3_kurgan_ipynb_ipynb.ipynb)
* [Тюмень (tumen)](https://github.com/GeoPlayerRu/electroprognosis/blob/main/SARIMAX/Копия_блокнота_SARIMAX3_tumen_ipynb_ipynb.ipynb)
* [Удмуртия (udmurt)](https://github.com/GeoPlayerRu/electroprognosis/blob/main/SARIMAX/Копия_блокнота_SARIMAX_udmurt_ipynb_(2).ipynb)
