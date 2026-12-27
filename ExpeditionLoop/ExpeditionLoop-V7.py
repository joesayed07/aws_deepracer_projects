def reward_function(params):
    # Read input parameters
    distance_from_center = params['distance_from_center']
    speed = params['speed']
    track_width = params['track_width']

    # Reward based on distance from center
    distance_reward = 1 - (distance_from_center / (track_width / 2)) ** 2

    # Reward based on speed
    speed_reward = speed ** 3

    reward = speed_reward + distance_reward

    return float(reward)