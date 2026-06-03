
#Purpose: Class to create a trading environment for the agent
###############################################################

import numpy as np
import gymnasium as gym

from gymnasium import spaces


class TradingEnv(gym.Env):

    def __init__(self, prices, initial_cash=10000):

        #Call the Gym constructor and pass it the data, 
        #This also receives the number of days to step through, inital balance, the action space (hold, buy, sell), and the observation space (AKA what the agen can see)
        super(TradingEnv, self).__init__()
        self.prices = prices
        self.n_steps = len(prices)
        self.initial_cash = initial_cash
        self.current_step = 0
        self.action_space = spaces.Discrete(3)
        self.observation_space = spaces.Box(low=0, high=np.inf, shape=(3,), dtype=np.float32)
        
        self.reset()
    

    def reset(self, seed=None, options=None):
        super().reset(seed=seed) 
        
        self.current_step = 0
        self.cash = self.initial_cash
        self.shares = 0
        
        return self._get_obs(), {}
    

    def _get_obs(self):

        price = self.prices[self.current_step]

        return np.array([price, self.shares, self.cash], dtype=np.float32)
    

    def step(self, action):

        price = self.prices[self.current_step]
        done = False

        #Potentially execute an action
        if action == 1 and self.cash >= price:  #This is a Buy
            self.shares += 1
            self.cash -= price
        elif action == 2 and self.shares > 0:  #This is a Sell
            self.shares -= 1
            self.cash += price
        
        self.current_step += 1

        terminated = self.current_step >= self.n_steps - 1
        truncated = False 
        
        next_price = self.prices[self.current_step]
        portfolio_value = self.cash + self.shares * next_price
        prev_value = self.cash + self.shares * price

        reward = portfolio_value - prev_value
        
        return self._get_obs(), reward, terminated, truncated, {}