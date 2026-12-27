def reward_function(params):
    # Read input parameters
    is_offtrack = params['is_offtrack']
    speed = params['speed']

    # Penalty for Going Off-track
    if is_offtrack:
        return 1e-3

    # Reward based on speed
    speed_reward = speed ** 4
    
    # Calculate total reward
    reward = speed_reward

    return float(reward)