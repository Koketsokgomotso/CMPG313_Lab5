import time

def simulate_path(path, visit_order, tot_cost):
    print("\n" + "="*50)
    print("TRUCK SIMULATION")
    print("="*50)
    print("\n Truck traveling...\n")
    for node in path:
        print(f"🚚 Car is now at: {node}")
        time.sleep(1)
    print("\n✅ Destination reached!")
    
    print("\n" + "="*50)
    print("SUMMARY")
    print("="*50)
    print(f"Visited Order: {visit_order}")
    print(f"Optimal Path: {' → '.join(path)}")
    print(f"Total Cost: {tot_cost} km")
    print("="*50)

