import gym
from gym import spaces
import numpy as np
import traci

class TrafficEnv(gym.Env):
    def __init__(self):
        super(TrafficEnv, self).__init__()

        # Action: 0 = red, 1 = green
        self.action_space = spaces.Discrete(2)

        # State: number of vehicles
        self.observation_space = spaces.Box(low=0, high=50, shape=(1,), dtype=np.float32)

    def reset(self):
        try:
            traci.close()
        except:
            pass

        traci.start(["sumo", "-c", "config.sumocfg"])
        return np.array([0], dtype=np.float32)

    def step(self, action):
        traci.simulationStep()

        vehicle_count = traci.vehicle.getIDCount()

        tls_ids = traci.trafficlight.getIDList()

        for tls in tls_ids:
            if action == 1:
                traci.trafficlight.setPhase(tls, 0)  # green
            else:
                traci.trafficlight.setPhase(tls, 2)  # red

        # Reward logic
        reward = -vehicle_count

        # Done condition
        done = False
        if traci.simulation.getMinExpectedNumber() == 0:
            done = True

        # Next state
        state = np.array([vehicle_count], dtype=np.float32)

        return state, reward, done, {}