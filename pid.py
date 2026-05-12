class PIDController:
    def _init_(self, Kp, Ki, Kd, setpoint=0):
        # Initialize PID constants and other variables
        self.Kp = Kp  # Proportional gain
        self.Ki = Ki  # Integral gain
        self.Kd = Kd  # Derivative gain
        self.setpoint = setpoint  # Desired target value
        self.integral = 0  # Integral term accumulator
        self.previous_error = 0  # Store previous error for derivative calculation
        self.dt = 0.1  # Time step (in seconds, should match update frequency)

    def update(self, current_value):
        # Calculate error
        error = self.setpoint - current_value
        
        # Calculate proportional term
        P = self.Kp * error
        
        # Calculate integral term
        self.integral += error * self.dt
        I = self.Ki * self.integral
        
        # Calculate derivative term
        derivative = (error - self.previous_error) / self.dt
        D = self.Kd * derivative
        
        # Calculate the control output
        output = P + I + D
        
        # Update previous error for next derivative calculation
        self.previous_error = error
        
        return output

# Example usage: controlling drone's altitude

# Define the PID controller with tuned parameters
altitude_pid = PIDController(Kp=1.0, Ki=0.1, Kd=0.05, setpoint=10)  # Target altitude is 10 units

# Simulated drone altitude loop
current_altitude = 0  # Start at ground level
for i in range(100):  # Simulate 100 time steps
    # Get control output from PID controller
    control_output = altitude_pid.update(current_altitude)
    
    # Apply control output to the drone's motors (simplified for example)
    # Assume the control output directly adjusts altitude (this is an oversimplification)
    current_altitude += control_output * altitude_pid.dt  # Adjust altitude based on control
    
    # Print the altitude to observe how it stabilizes
    print(f"Time {i*altitude_pid.dt:.1f}s, Altitude: {current_altitude:.2f}")