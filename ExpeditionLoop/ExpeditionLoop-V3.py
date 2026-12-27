def reward_function(params):
    # Read input parameters
    abs_steering = abs(params['steering_angle'])
    all_wheels_on_track = params['all_wheels_on_track']
    distance_from_center = params['distance_from_center']
    progress = params['progress']
    speed = params['speed']
    track_width = params['track_width']

    # Define markers based on track width
    marker_1 = 0.1 * track_width
    marker_2 = 0.25 * track_width
    marker_3 = 0.5 * track_width
    
    # Reward based on distance from center
    if distance_from_center <= marker_1:
        reward = 1.0
    elif distance_from_center <= marker_2:
        reward = 0.5
    elif distance_from_center <= marker_3:
        reward = 0.1
    else:
        reward = 1e-3  # likely crashed or close to off track

    # Add reward if all wheels are on track
    if all_wheels_on_track:
        reward += 0.3  # Reduced reward for staying on track

    # Penalize for excessive steering
    ABS_STEERING_THRESHOLD = 15
    if abs_steering > ABS_STEERING_THRESHOLD:
        reward *= 0.5
    
    # Reward based on speed
    reward += speed

    # Reward based on distance traveled
    reward += progress / 100

    return float(reward)