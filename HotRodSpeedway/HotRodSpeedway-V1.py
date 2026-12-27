import math

def reward_function(params):
    # Read input parameters
    closest_waypoints = params['closest_waypoints']
    heading = params['heading']
    is_offtrack = params['is_offtrack']
    progress = params['progress']
    speed = params['speed']
    waypoints = params['waypoints']

    # Penalty for Going Off-track
    if is_offtrack:
        return 1e-3
    
    # Calculate the direction of the center line based on the closest waypoints
    next_point = waypoints[closest_waypoints[1]]
    prev_point = waypoints[closest_waypoints[0]]

    # Calculate the direction in radius, arctan2(dy, dx), the result is (-pi, pi) in radians
    track_direction = math.atan2(next_point[1] - prev_point[1], next_point[0] - prev_point[0])
    # Convert to degrees
    track_direction = math.degrees(track_direction)

    # Calculate the difference between the track direction and the heading direction of the car
    direction_diff = abs(track_direction - heading)
    if direction_diff > 180:
        direction_diff = 360 - direction_diff

    # Direction penalty with a threshold of 30 degrees
    direction_penalty = max(1.0 - (direction_diff / 30.0), 0.0)

    # Reward based on speed and track segment type
    if direction_diff < 10:  # Slightly straight segment
        speed_reward = (speed / 4) ** 2  # Encourage higher speed
    else:  # Curved segment
        speed_reward = max(0, 1 - ((speed - 0.5) / 3.5) ** 2)  # Encourage slower speed for better control

    # Reward based on distance traveled
    progress_reward = progress / 100

    # Combine the rewards with the direction penalty
    reward = (speed_reward * direction_penalty) + progress_reward

    return float(reward)