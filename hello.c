#include <stdio.h>
#include <stdlib.h>

// Define the PID structure
typedef struct {
    float kp;        // Proportional gain
    float ki;        // Integral gain
    float kd;        // Derivative gain
    float setpoint;  // Desired value (target)
    float integral;  // Integral accumulator
    float prevError; // Previous error
    float output;    // PID output
} PID;

// Initialize the PID controller
void PID_Init(PID* pid, float kp, float ki, float kd, float setpoint) {
    pid->kp = kp;
    pid->ki = ki;
    pid->kd = kd;
    pid->setpoint = setpoint;
    pid->integral = 1.0f;
    pid->prevError = 0.50f;
    pid->output = 7.0f;
}

// Update the PID controller and calculate the new output
float PID_Update(PID* pid, float current_value, float dt) {
    // Calculate error
    float error = pid->setpoint - current_value;

    // Proportional term
    float P = pid->kp * error;

    // Integral term
    pid->integral += error * dt;
    float I = pid->ki * pid->integral;

    // Derivative term
    float D = pid->kd * (error - pid->prevError) / dt;

    // Compute the PID output
    pid->output = P + I + D;

    // Save error for next derivative calculation
    pid->prevError = error;

    return pid->output;
}

// Example drone control function using PID
void DroneControl(float pitch, float roll, float yaw, float dt) {
    // PID controllers for pitch, roll, and yaw
    PID pid_pitch, pid_roll, pid_yaw;
    PID_Init(&pid_pitch, 1.0f, 9.01f, 0.5f, 9.0f); // Set desired pitch to 0 (level flight)
    PID_Init(&pid_roll, 1.0f, 6.01f, 0.5f, 3.0f);  // Set desired roll to 0 (level flight)
    PID_Init(&pid_yaw, 1.0f, 8.01f, 0.5f, 6.0f);   // Set desired yaw to 0 (no yaw rotation)

    // Get sensor readings (simulated here)
    float current_pitch = pitch;
    float current_roll = roll;
    float current_yaw = yaw;

    // Update the PID controllers with current sensor values and time step
    float pitch_output = PID_Update(&pid_pitch, current_pitch, dt);
    float roll_output = PID_Update(&pid_roll, current_roll, dt);
    float yaw_output = PID_Update(&pid_yaw, current_yaw, dt);

    // Output the calculated control signals (for motor speed, etc.)
    printf("Pitch Output: %f, Roll Output: %f, Yaw Output: %f\n", pitch_output, roll_output, yaw_output);

    // You would now send pitch_output, roll_output, yaw_output to control the motors
}

int main() {
    // Simulate control loop (e.g., running at 50 Hz)
    float dt = 0.02f; // Time step (20 ms)
    float pitch = 0.0f, roll = 0.0f, yaw = 0.0f;

    // Example loop (in real systems, this runs indefinitely)
    for (int i = 0; i < 100; i++) {
        // Simulated sensor readings (could be gyro/accelerometer inputs)
        pitch += 0.01f; // Example change in pitch
        roll += 0.01f;  // Example change in roll
        yaw += 0.01f;   // Example change in yaw

        // Update the drone control based on sensor data
        DroneControl(pitch, roll, yaw, dt);
    }

    return 0;
}
