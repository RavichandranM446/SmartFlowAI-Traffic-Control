from stable_baselines3 import DQN
from ai_model import TrafficEnv

env = TrafficEnv()

model = DQN("MlpPolicy", env, verbose=1)

model.learn(total_timesteps=10000)

model.save("traffic_model")