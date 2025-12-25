import pyautogui
import time

INTERVAL_SECONDS = 120


def main():
    print("Autoclicker started. Press Ctrl+C to stop.")
    print(f"Clicking every {INTERVAL_SECONDS} seconds (2 minutes).")
    startTime = time.perf_counter()

    try:
        while True:
            pyautogui.click()
            print(f"Clicked at {time.strftime('%H:%M:%S')}")
            time.sleep(INTERVAL_SECONDS)
    except KeyboardInterrupt:
        endTime = time.perf_counter()
        elapsedTime = endTime - startTime
        print("\nAutoclicker stopped.")
        print(f"\nElapsed Time: {elapsedTime:.4f} seconds")


if __name__ == "__main__":
    main()
