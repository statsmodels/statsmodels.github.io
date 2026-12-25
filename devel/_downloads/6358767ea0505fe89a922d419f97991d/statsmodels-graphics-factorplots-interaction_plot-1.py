import numpy as np
from statsmodels.graphics.factorplots import interaction_plot
rng = np.random.default_rng(12345)
weight = rng.integers(1, 4, size=60)
duration = rng.integers(1, 3, size=60)
days = np.log(rng.integers(1, 30, size=60))
fig = interaction_plot(weight, duration, days,
            colors=['red','blue'], markers=['D','^'], ms=10)
import matplotlib.pyplot as plt
#plt.show()