#Purpose: Class to setup the agent and test it with trading decisions
#####################################################################

import numpy as np

from stable_baselines3 import PPO
from trading import TradingEnv


prices = np.sin(np.linspace(0, 50, 500)) * 20 + 100

env = TradingEnv(prices)

model = PPO.load("SmartTradingAgent")

obs, _ = env.reset()
done = False


while not done:

    action, _ = model.predict(obs)
    obs, reward, terminated, truncated, _ = env.step(action)
    
    done = terminated or truncated

    print(f"Step: {env.current_step}, Action: {action}, Portfolio Value: {env.cash + env.shares * obs[0]:.2f}")