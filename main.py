import os
import subprocess

def run_tests():
    test_dir = "./tests"
    for script in os.listdir(test_dir):
        if script.endswith(".py"):
            path = os.path.join(test_dir, script)
            print(f"\n[RUNNING] {script}")
            subprocess.run(["python3", path])

if __name__ == "__main__":
    run_tests()
