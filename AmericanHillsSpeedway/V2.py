def reward_function(params):
    # Read input parameters
    is_offtrack = params['is_offtrack']
    speed = params['speed']

    # Penalty for Going Off-track
    if is_offtrack:
        return 1e-3

    # Calculate speed difference from target speed of 1.0 m/s
    speed_diff = abs(1 - speed)

    # Define reward based on speed difference
    if speed_diff < 0.05:
        speed_reward = (1 - speed_diff) ** 2  # Squared reward for very close speeds
    elif speed_diff < 0.1:
        speed_reward = 1 - (speed_diff * 10)  # Linear reward for moderately close speeds
    else:
        speed_reward = 1e-3  # Minimal reward for larger deviations

    # Calculate total reward
    reward = speed_reward

    return float(reward)