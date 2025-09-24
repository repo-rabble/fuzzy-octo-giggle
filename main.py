# main.py
# Entry point

from utils import generate_id, save_data
from config import load_config
import time

def run_task(steps=5):
    config = load_config()
    print(f"[INFO] Running in mode: {config['mode']}")
    
    results = []
    for i in range(steps):
        task_id = generate_id()
        print(f"[TASK {i+1}] Generated ID: {task_id}")
        results.append({"step": i+1, "id": task_id})
        time.sleep(0.01)
    
    save_data("output.json", results)
    print("[INFO] Task complete. Results saved to output.json")

if __name__ == "__main__":
    run_task()
