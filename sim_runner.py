import time
from env import DubaiVertiportEnv

def run_simulation():
    print("Starting Dubai Vertiport Simulation...")
    env = DubaiVertiportEnv()
    obs, info = env.reset()
    
    total_reward = 0
    steps = 0
    safe_landings = 0
    collisions = 0
    max_steps = 100
    
    start_time = time.time()
    
    # Run for max_steps
    for i in range(max_steps):
        # Sample random action (velocity x, y, z)
        action = env.action_space.sample() 
        obs, reward, done, truncated, info = env.step(action)
        
        total_reward += reward
        steps += 1
        
        # Mock metrics logic for demonstration
        # In real sim, reward would be negative for collision
        if reward >= 0:
            safe_landings += 1
        else:
            collisions += 1
            
        if done or truncated:
            obs, info = env.reset()
            
    end_time = time.time()
    safety_rate = safe_landings / steps if steps > 0 else 0
    
    print(f"Simulation Complete in {end_time - start_time:.2f}s")
    print(f"Total Steps: {steps}")
    print(f"Total Reward: {total_reward:.2f}")
    print(f"Safety Rate: {safety_rate * 100:.2f}% (Mock Metric)")

if __name__ == "__main__":
    run_simulation()
