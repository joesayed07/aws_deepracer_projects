def reward_function(params):
    # Read input parameters
    abs_steering = abs(params['steering_angle'])
    all_wheels_on_track = params['all_wheels_on_track']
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
        reward = 1.0
    elif distance_from_center <= marker_2:
        reward = 0.7
    elif distance_from_center <= marker_3:
        reward = 0.4
    else:
        reward = 1e-3  # Close to off track

    # Add reward if all wheels are on track
    if all_wheels_on_track:
        reward += 0.3

    # Penalize for excessive steering
    ABS_STEERING_THRESHOLD = 15
    if abs_steering > ABS_STEERING_THRESHOLD:
        steering_penalty = 1 - (abs_steering / 30)
        reward *= max(steering_penalty, 0.1)  # Ensure a minimum reward
    
    # Reward based on speed
    MIN_SPEED_THRESHOLD = 0.8
    MAX_SPEED_THRESHOLD = 1.0

    if speed < MIN_SPEED_THRESHOLD:
        # Give some reward but less, encouraging acceleration
        speed_reward = (speed / MIN_SPEED_THRESHOLD) * 0.5
    elif speed <= MAX_SPEED_THRESHOLD:
        # Full reward for optimal speed range
        speed_reward = 0.5 + (speed - MIN_SPEED_THRESHOLD) / (MAX_SPEED_THRESHOLD - MIN_SPEED_THRESHOLD) * 0.5
    else:
        # Max reward for exceeding the maximum threshold
        speed_reward = 1.0

    reward += speed_reward

    # Reward based on distance traveled
    reward += (progress / 100) * 0.5  # Normalize and scale progress reward

    return float(reward)