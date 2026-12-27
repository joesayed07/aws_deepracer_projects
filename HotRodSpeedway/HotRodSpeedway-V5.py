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
    
    # Define current segment
    current_segment_start = waypoints[closest_waypoints[0]]
    current_segment_end = waypoints[closest_waypoints[1]]
    
    # Define previous and next segments for curvature calculation
    prev_segment_start = waypoints[closest_waypoints[0] - 1] if closest_waypoints[0] > 0 else current_segment_start
    next_segment_end = waypoints[closest_waypoints[1] + 1] if closest_waypoints[1] < len(waypoints) - 1 else current_segment_end
    
    # Calculate direction of the previous and next segments
    def direction(start, end):
        return math.degrees(math.atan2(end[1] - start[1], end[0] - start[0]))

    prev_direction = direction(prev_segment_start, current_segment_start)
    next_direction = direction(current_segment_end, next_segment_end)
    
    # Calculate curvature
    curvature = abs(next_direction - prev_direction)
    if curvature > 180:
        curvature = 360 - curvature

    # Calculate the direction of the center line based on the closest waypoints
    track_direction = direction(current_segment_start, current_segment_end)

    # Calculate the difference between the track direction and the heading direction of the car
    direction_diff = abs(track_direction - heading)
    if direction_diff > 180:
        direction_diff = 360 - direction_diff

    # Direction penalty with a threshold of 30 degrees
    direction_penalty = max(1.0 - (direction_diff / 30.0), 0.0)

    # Reward based on speed and track segment type
    if curvature < 5:  # Slightly straight segment
        speed_reward = (speed / 3) ** 2  # Encourage higher speed
    else:  # Curved segment
        speed_reward = max(0, 1 - ((speed - 1.5) / 2.5) ** 2)  # Encourage slower speed for better control

    # Reward based on distance traveled
    progress_reward = progress / 100

    # Adaptive Curvature-Based Weighting
    if curvature > 5:  # For tighter curves
        speed_weight = 0.4
        progress_weight = 0.6
    else:  # For straighter segments
        speed_weight = 0.7
        progress_weight = 0.3

    # Combine the rewards with the direction penalty and curvature
    reward = ((speed_weight * speed_reward) + (progress_weight * progress_reward)) * direction_penalty

    return float(reward)