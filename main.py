import matplotlib.pyplot as plt
import numpy as np

# Chiziqli grafik uchun ma'lumotlar
x = np.linspace(0, 10, 100)
y = 2 * x + 1

# Gistogramma grafik uchun ma'lumotlar
data = np.random.randn(1000)
bins = np.linspace(-5, 5, 20)

# Grafiklar chizish
plt.figure(figsize=(10, 6))

# Chiziqli grafik
plt.subplot(1, 2, 1)
plt.plot(x, y)
plt.title('Chiziqli Grafik')
plt.xlabel('X')
plt.ylabel('Y')

# Gistogramma grafik
plt.subplot(1, 2, 2)
plt.hist(data, bins=bins, alpha=0.7, color='g')
plt.title('Gistogramma Grafik')
plt.xlabel('X')
plt.ylabel('Y')

# Grafiklarni ko'rsatish
plt.tight_layout()
plt.show()
