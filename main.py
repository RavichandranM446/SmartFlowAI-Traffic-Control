import traci

# SUMO config file
sumoCmd = ["sumo-gui", "-c", "config.sumocfg"]

# Start simulation
traci.start(sumoCmd)

step = 0

while step < 1000:
    traci.simulationStep()

    # Get number of vehicles in simulation
    vehicle_count = traci.vehicle.getIDCount()

    print("Step:", step, "Vehicles:", vehicle_count)

    # Get all traffic lights
    tls_ids = traci.trafficlight.getIDList()

    for tls in tls_ids:
        if vehicle_count > 5:
            # Set GREEN phase
            traci.trafficlight.setPhase(tls, 0)
            print("GREEN signal")
        else:
            # Set RED phase
            traci.trafficlight.setPhase(tls, 2)
            print("RED signal")

    step += 1

traci.close()