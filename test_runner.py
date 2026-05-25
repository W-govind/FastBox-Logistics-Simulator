import os
import sys
from simulator import LogisticsSimulator

def run_tests():
    test_directory = "Python Assignment -2026/Python Assignment(Delivery System Test Cases)"
    base_case = "Python Assignment -2026/base_case.json"
    
    test_files = []
    
    # Add base case
    if os.path.exists(base_case):
        test_files.append(("Base Case", base_case))
    else:
        print("\033[91mWarning: base_case.json not found!\033[0m")
        
    # Add test cases 1 to 10
    if os.path.exists(test_directory):
        for i in range(1, 11):
            filename = f"test_case_{i}.json"
            filepath = os.path.join(test_directory, filename)
            if os.path.exists(filepath):
                test_files.append((f"Test Case {i}", filepath))
            else:
                print(f"\033[91mWarning: {filename} not found in {test_directory}!\033[0m")
    else:
        print(f"\033[91mWarning: Test cases directory {test_directory} not found!\033[0m")

    if not test_files:
        print("\033[91mError: No test case files found to run.\033[0m")
        sys.exit(1)

    print("\n" + "="*80)
    print("             FASTBOX LOGISTICS SIMULATOR - AUTOMATED TEST SUITE              ")
    print("="*80)
    print(f"{'Test Target':15s} | {'Warehouses':10s} | {'Agents':8s} | {'Packages':8s} | {'Top Performer':13s} | {'Status':8s}")
    print("-"*80)

    all_passed = True
    
    for label, path in test_files:
        try:
            simulator = LogisticsSimulator()
            simulator.load_data(path)
            
            # Execute standard simulation (dynamic mode)
            simulator.run_simulation(mode="dynamic", delay_enabled=False)
            report = simulator.generate_report()
            
            # Basic validation checks
            total_delivered = sum(a.packages_delivered for a in simulator.agents)
            total_packages = len(simulator.packages)
            
            # Verification: Make sure total packages delivered matches total packages
            if total_delivered != total_packages:
                raise ValueError(f"Package delivery count mismatch: Delivered {total_delivered}/{total_packages}")
                
            status_str = "\033[92mPASS\033[0m" if sys.stdout.isatty() else "PASS"
            best_agent = report.get("best_agent") or "N/A"
            
            print(f"{label:15s} | {len(simulator.warehouses):10d} | {len(simulator.agents):8d} | {total_packages:8d} | {best_agent:13s} | {status_str:8s}")
            
        except Exception as e:
            status_str = "\033[91mFAIL\033[0m" if sys.stdout.isatty() else "FAIL"
            print(f"{label:15s} | {'Error':10s} | {'Error':8s} | {'Error':8s} | {'Error':13s} | {status_str:8s}")
            print(f"   \033[90m↳ Reason: {e}\033[0m")
            all_passed = False

    print("="*80)
    if all_passed:
        print("\033[92m[SUCCESS] All test cases parsed and executed perfectly with 100% data integrity!\033[0m")
    else:
        print("\033[91m[FAILURE] One or more test cases encountered an error. Review the logs above.\033[0m")
        sys.exit(1)
    print("="*80 + "\n")

if __name__ == "__main__":
    run_tests()
