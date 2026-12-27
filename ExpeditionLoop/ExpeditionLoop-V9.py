def reward_function(params):
    # Read input parameters
    distance_from_center = params['distance_from_center']
    is_offtrack = params['is_offtrack']
    progress = params['progress']
    speed = params['speed']
    track_width = params['track_width']

    # Penalty for Going Off-track
    if is_offtrack:
        return 1e-3

    # Reward based on distance from center
    distance_reward = 1 - (distance_from_center / (track_width / 2)) ** 4

    # Reward based on speed
    speed_reward = speed ** 3

    # Reward based on distance traveled
    progress_reward = progress / 100

    reward = (distance_reward * speed_reward) + progress_reward

    return float(reward)