from src.realtime.realtime_combined import run_realtime_combined

def main():
    print("Starting CrickEye Smart Cricket Coach...")
    run_realtime_combined()
    # Later:
    # - call ball tracking
    # - compute metrics
    # - generate reports

if __name__ == "__main__":
    main()
