# Action space- 4 motors with range of values [-1,1]
Observation Space
State consists of hull 
    1)angle speed,
    2)angular velocity, 
    3)horizontal speed,
    4)vertical speed,
    5)position of joints and joints angular speed, 
    6)legs contact with ground, 
    7)10 lidar rangefinder measurements
There are no coordinates in the state vector.

Rewards
Reward is given for moving forward
 totaling 300+ points up to the far end.
    If the robot falls, it gets -100. 
    Applying motor torque costs a small amount of points. 
    A more optimal agent will get a better score.

Episode Termination
The episode will terminate if the hull gets in contact with the ground or if the walker exceeds the right end of the terrain length.