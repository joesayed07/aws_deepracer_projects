def reward_function(params):
    # Read input parameters
    abs_steering = abs(params['steering_angle'])
    distance_from_center = params['distance_from_center']
    is_offtrack = params['is_offtrack']
    progress = params['progress']
    speed = params['speed']
    track_width = params['track_width']

    # Penalty for Going Off-track
    if is_offtrack:
        return 1e-3

    # Reward based on distance from center
    distance_reward = 1 - (distance_from_center / (track_width / 2)) ** 2

    # Reward based on speed
    speed_reward = speed ** 2

    # Reward based on distance traveled
    progress_reward = progress / 100

    # Penalty for excessive steering
    ABS_STEERING_THRESHOLD = 15
    steering_penalty = 0.8 if abs_steering > ABS_STEERING_THRESHOLD else 1.0

    reward = (distance_reward + speed_reward + progress_reward) * steering_penalty

    return float(reward)