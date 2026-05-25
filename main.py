import sys
import os
import argparse
from simulator import LogisticsSimulator

def main():
    parser = argparse.ArgumentParser(
        description="FastBox Logistics Simulator - Python Developer Coding Assignment",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --file base                               # Run standard base_case.json
  python main.py --file 7                                  # Run test_case_7.json
  python main.py --file test_case_2.json                   # Run specific file path
  python main.py --mode static                             # Run static sequential routing
  python main.py --mode dynamic --delay --csv --ascii      # Run with delays, CSV export, and ASCII map
"""
    )
    
    parser.add_argument(
        "--file", "-f",
        default="base",
        help="Input JSON. Can be 'base', an integer 1-10, or a file path (default: 'base')"
    )
    parser.add_argument(
        "--mode", "-m",
        choices=["dynamic", "static"],
        default="dynamic",
        help="Routing algorithm. 'dynamic' for real-time closest agent, 'static' for sequential proximity (default: 'dynamic')"
    )
    parser.add_argument(
        "--delay", "-d",
        action="store_true",
        help="Enable random traffic and congestion delays during travel"
    )
    parser.add_argument(
        "--ascii", "-a",
        action="store_true",
        help="Print a beautiful ASCII visualization of routes on the terminal"
    )
    parser.add_argument(
        "--csv", "-c",
        action="store_true",
        help="Export top performer metrics to top_performer.csv"
    )
    parser.add_argument(
        "--mid-day",
        nargs=2,
        type=float,
        metavar=("X", "Y"),
        help="Coordinates where a new agent 'A_NEW' joins the team mid-day (e.g. 50 50)"
    )

    args = parser.parse_args()

    # Determine file path
    file_arg = args.file
    if file_arg.lower() == "base":
        file_path = "Python Assignment -2026/base_case.json"
    elif file_arg.isdigit():
        file_path = f"Python Assignment -2026/Python Assignment(Delivery System Test Cases)/test_case_{file_arg}.json"
    else:
        file_path = file_arg

    if not os.path.exists(file_path):
        # Fallback search inside directory if only filename is given
        alt_path = os.path.join("Python Assignment -2026/Python Assignment(Delivery System Test Cases)", file_path)
        if os.path.exists(alt_path):
            file_path = alt_path
        else:
            print(f"\033[91mError: File path '{file_path}' does not exist.\033[0m")
            sys.exit(1)

    print(f"\n==================================================")
    print(f"      FASTBOX LOGISTICS SIMULATOR STARTED         ")
    print(f"==================================================")
    print(f"[*] Input File        : {file_path}")
    print(f"[*] Routing Mode      : {args.mode.upper()}")
    print(f"[*] Traffic Delays    : {'ENABLED' if args.delay else 'DISABLED'}")
    print(f"[*] ASCII Map Visual  : {'ENABLED' if args.ascii else 'DISABLED'}")
    print(f"[*] Export CSV Report : {'ENABLED' if args.csv else 'DISABLED'}")
    if args.mid_day:
        print(f"[*] Mid-day Agent Join: ENABLED at coordinates {args.mid_day}")
    print(f"==================================================")

    # Initialize and run simulator
    simulator = LogisticsSimulator()
    
    try:
        print("[*] Parsing JSON input file...")
        simulator.load_data(file_path)
        print(f"    Loaded {len(simulator.warehouses)} Warehouses, {len(simulator.agents)} Agents, and {len(simulator.packages)} Packages successfully.")
        
        print("[*] Running simulation model...")
        simulator.run_simulation(
            mode=args.mode,
            delay_enabled=args.delay,
            mid_day_agent_coord=args.mid_day
        )
        print("    Simulation completed.")

        # Generate report
        report = simulator.generate_report()

        # Output results to report.json
        import json
        with open("report.json", "w", encoding="utf-8") as f:
            json.dump(report, f, indent=4)
        print("[*] Saved results to 'report.json'.")

        # Display brief summary of results
        print("\n--- Simulation Summary ---")
        best_agent = report.get("best_agent")
        for key, stats in report.items():
            if key == "best_agent":
                continue
            is_best = " (TOP PERFORMER)" if key == best_agent else ""
            print(f"Agent {key:5s} | Delivered: {stats['packages_delivered']:2d} | Dist: {stats['total_distance']:7.2f} | Eff: {stats['efficiency']:6.2f}{is_best}")
        print(f"Best Agent: {best_agent}\n")

        # Bonus 1: Delays summary
        if args.delay:
            print("--- Traffic Delay Logs ---")
            for agent in simulator.agents:
                print(f"Agent {agent.id:5s} accumulated {round(agent.delay_minutes, 2):6.2f} minutes of traffic congestion delays.")
            print()

        # Bonus 2: Visualize Routes in ASCII
        if args.ascii:
            simulator.visualize_routes_ascii()

        # Bonus 4: Export to CSV
        if args.csv:
            simulator.export_top_performer_csv(report, "top_performer.csv")

        print("==================================================")
        print("      FASTBOX LOGISTICS SIMULATOR FINISHED        ")
        print("==================================================")

    except Exception as e:
        print(f"\033[91mAn error occurred during simulation execution: {e}\033[0m")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
