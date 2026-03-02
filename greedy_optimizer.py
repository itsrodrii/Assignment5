"""
Greedy Algorithms Assignment
Implement three greedy algorithms for delivery optimization.
"""

import json
import time


# ============================================================================
# PART 1: PACKAGE PRIORITIZATION (Activity Selection)
# ============================================================================

def maximize_deliveries(time_windows):
    """
    Schedule the maximum number of deliveries given time window constraints.
    
    This is the activity selection problem. Each delivery has a start and end time.
    You can only do one delivery at a time. A new delivery can start when the 
    previous one ends.
    
    Args:
        time_windows (list): List of dicts with 'delivery_id', 'start', 'end'
    
    Returns:
        list: List of delivery_ids that can be completed (maximum number possible)
    """
    sorted_windows = sorted(time_windows, key=lambda x: x['end'])
    
    selected = []
    last_end = float('-inf')

    for window in sorted_windows:
        if window['start'] >= last_end:
            selected.append(window['delivery_id'])
            last_end = window['end']

    return selected


# ============================================================================
# PART 2: TRUCK LOADING (Fractional Knapsack)
# ============================================================================

def optimize_truck_load(packages, weight_limit):
    """
    Maximize total priority value of packages loaded within weight constraint.
    
    This is the fractional knapsack problem. You can take fractions of packages
    (e.g., deliver part of a package). Goal is to maximize priority value while
    staying within the weight limit.
    """
    items = []
    for p in packages:
        ratio = p['priority'] / p['weight']
        items.append((p, ratio))

    items.sort(key=lambda x: x[1], reverse=True)

    total_priority = 0
    total_weight = 0
    selected = []

    for item, ratio in items:
        if total_weight + item['weight'] <= weight_limit:
            selected.append({'package_id': item['package_id'], 'fraction': 1.0})
            total_priority += item['priority']
            total_weight += item['weight']
        else:
            remaining = weight_limit - total_weight
            if remaining <= 0:
                break
            fraction = remaining / item['weight']
            selected.append({'package_id': item['package_id'], 'fraction': fraction})
            total_priority += item['priority'] * fraction
            total_weight += remaining
            break

    return {
        'total_priority': total_priority,
        'total_weight': total_weight,
        'packages': selected
    }


# ============================================================================
# PART 3: DRIVER ASSIGNMENT (Interval Scheduling)
# ============================================================================

def minimize_drivers(deliveries):
    """
    Assign deliveries to the minimum number of drivers needed.
    
    Each delivery has a start and end time. A driver can do a delivery if it 
    doesn't overlap with their other assigned deliveries. Goal is to use the
    fewest drivers possible.
    """
    sorted_deliveries = sorted(deliveries, key=lambda x: x['start'])

    drivers = []
    assignments = []

    for delivery in sorted_deliveries:
        assigned = False

        for i in range(len(drivers)):
            if delivery['start'] >= drivers[i]:
                drivers[i] = delivery['end']
                assignments[i].append(delivery['delivery_id'])
                assigned = True
                break

        if not assigned:
            drivers.append(delivery['end'])
            assignments.append([delivery['delivery_id']])

    return {
        'num_drivers': len(drivers),
        'assignments': assignments
    }


# ============================================================================
# TESTING & BENCHMARKING
# ============================================================================

def load_scenario(filename):
    """Load a scenario from JSON file."""
    with open(f"scenarios/{filename}", "r") as f:
        return json.load(f)


def test_package_prioritization():
    print("="*70)
    print("TESTING PACKAGE PRIORITIZATION")
    print("="*70 + "\n")
    
    test1 = [
        {'delivery_id': 'A', 'start': 1, 'end': 2},
        {'delivery_id': 'B', 'start': 3, 'end': 4},
        {'delivery_id': 'C', 'start': 5, 'end': 6}
    ]
    result1 = maximize_deliveries(test1)
    print(f"Test 1: Non-overlapping")
    print(f"  Expected: 3 deliveries")
    print(f"  Got: {len(result1)} deliveries")
    print(f"  {'✓ PASS' if len(result1) == 3 else '✗ FAIL'}\n")


def test_truck_loading():
    print("="*70)
    print("TESTING TRUCK LOADING")
    print("="*70 + "\n")
    
    packages2 = [
        {'package_id': 'A', 'weight': 10, 'priority': 60},
        {'package_id': 'B', 'weight': 20, 'priority': 100},
        {'package_id': 'C', 'weight': 30, 'priority': 120}
    ]
    result2 = optimize_truck_load(packages2, 50)
    print(f"Test 2: Fractional knapsack")
    print(f"  Got: Priority = {result2['total_priority']}, weight = {result2['total_weight']}")
    print(f"  Packages: {result2['packages']}\n")


def test_driver_assignment():
    print("="*70)
    print("TESTING DRIVER ASSIGNMENT")
    print("="*70 + "\n")
    
    deliveries3 = [
        {'delivery_id': 'A', 'start': 1, 'end': 3},
        {'delivery_id': 'B', 'start': 2, 'end': 4},
        {'delivery_id': 'C', 'start': 4, 'end': 6},
        {'delivery_id': 'D', 'start': 5, 'end': 7}
    ]
    result3 = minimize_drivers(deliveries3)
    print(f"Test 3: Mixed overlapping")
    print(f"  Got: {result3['num_drivers']} drivers")
    print(f"  Assignments: {result3['assignments']}\n")


if __name__ == "__main__":
    print("GREEDY ALGORITHMS ASSIGNMENT - READY\n")
    
    test_package_prioritization()
    test_truck_loading()
    test_driver_assignment()