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

    # Define markers based on track width
    marker_1 = 0.1 * track_width
    marker_2 = 0.25 * track_width
    marker_3 = 0.5 * track_width
    
    # Reward based on distance from center
    if distance_from_center <= marker_1:
        reward = 1.2
    elif distance_from_center <= marker_2:
        reward = 0.8
    elif distance_from_center <= marker_3:
        reward = 0.2
    else:
        reward = 1e-3  # Close to off track
    
    # Reward based on speed
    MIN_OPTIMAL_SPEED = 0.9
    if speed >= MIN_OPTIMAL_SPEED:
        reward += 1.0
    else:
        reward += 0.2

    # Reward based on distance traveled
    reward += progress / 100

    # Penalize for excessive steering
    ABS_STEERING_THRESHOLD = 20
    if abs_steering > ABS_STEERING_THRESHOLD:
        reward *= 0.8

    return float(reward)