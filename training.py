
#Purpose: Class to train the model for 50,000 timesteps (days) and saves the model
###################################################################################

import numpy as np

from stable_baselines3 import PPO
from trading import TradingEnv


#Simulate a series of prices. 
#These oscilate right around $100
prices = np.sin(np.linspace(0, 50, 500)) * 20 + 100

#Instantiation the environment
env = TradingEnv(prices)

#Initialize the model
model = PPO("MlpPolicy", env, verbose=1)

#Perform the training. Each timestep is a day.
model.learn(total_timesteps=50000)

#Save the trained agent
model.save("SmartTradingAgent")