import pandas as pd
import matplotlib.pyplot as plt

data = {'name': ['Alice', 'Bob', 'Charlie', 'David'],
        'age': [24, 27, 22, 32]}

df = pd.DataFrame(data)
plt.(df['name'], df['age'])
plt.xlabel('Name')
plt.ylabel('Age')
plt.title('Age of Individuals')
plt.show()