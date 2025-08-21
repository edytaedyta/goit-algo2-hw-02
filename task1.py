from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
   
    jobs = [PrintJob(**job) for job in print_jobs]
    cons = PrinterConstraints(**constraints)

    
    jobs.sort(key=lambda j: j.priority)

    print_order = []
    total_time = 0

  
    i = 0
    n = len(jobs)
    while i < n:
        current_volume = 0
        current_items = 0
        batch = []

        for j in range(i, n):
            job = jobs[j]
            if (current_items + 1 <= cons.max_items) and (current_volume + job.volume <= cons.max_volume):
                batch.append(job)
                current_items += 1
                current_volume += job.volume
            else:
            
                break
        
    
        batch_time = max(job.print_time for job in batch)
        total_time += batch_time
    
        print_order.extend(job.id for job in batch)

       
        i += len(batch)

    return {
        "print_order": print_order,
        "total_time": total_time
    }

# Testing
def test_printing_optimization():
    # Test 1: Models with the same priority
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Тест 2: Models with different priorities
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},  
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},  
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}  
    ]

    # Тест 3: Exceeding volume constraints
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Test 1 (same priority):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Print order: {result1['print_order']}")
    print(f"Total time: {result1['total_time']} minutes")

    print("Test 2 (different priorities):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Print order: {result2['print_order']}")
    print(f"Total time: {result2['total_time']} minutes")

    print("Test 3 (exceeding constraints):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Print order: {result3['print_order']}")
    print(f"Total time: {result3['total_time']} minutes")

if __name__ == "__main__":
    test_printing_optimization()