
traffic_logs = [
    "id:501,zone:A1,vehicle:Car,speed:62,time:08:30,violations:[None],status:Smooth",
    "id:502,zone:A1,vehicle:Bike,speed:85,time:09:10,violations:[Helmet],status:Busy",
    "id:503,zone:B2,vehicle:Bus,speed:45,time:17:25,violations:[None],status:Smooth",
    "id:504,zone:C3,vehicle:Car,speed:110,time:14:15,violations:[Overspeed],status:Congested",
    "id:505,zone:A1,vehicle:Truck,speed:40,time:18:50,violations:[None],status:Smooth"
]

# Convert log strings to dictionaries   Q:1
def convert_to_dict(logs):
    parts = logs.split(",")
    data = {}
    for p in parts:
        key, value = p.split(":", 1)
        data[key] = value
    return data

traffic_dict = [convert_to_dict(log) for log in traffic_logs]
for d in traffic_dict:
    print(d)
    


# Calculate average speed          Q:2
def average_speed(traffic_dict):
    total_speed = sum(int(d['speed']) for d in traffic_dict)
    avg_speed = total_speed / len(traffic_dict)
    return avg_speed

print("Average Speed:", average_speed(traffic_dict))

#calculate peak hour         Q:3
def peak_hour(traffic_dict):
    hours_count = {}
    
    for d in traffic_dict:
        hour = int(d['time'].split(":")[0])
        if hour in hours_count:
            hours_count[hour] += 1
        else:
            hours_count[hour] = 1
    
    max_count = 0
    peak = None
    for hour, count in hours_count.items():
        if count > max_count:
            max_count = count
            peak = hour
    
    return peak, max_count

peak, count = peak_hour(traffic_dict)
print(f"Peak hour: {peak}:00 with {count} entries")


#   fast_vehicles   Q:4

def speed_vehicle(traffic_dict):
    print("Vehicles with speed greater than 80 km/h:")
    for d in traffic_dict:
        speed = int(d['speed'])
        if speed > 80:
            print(d['vehicle'])

speed_vehicle(traffic_dict)

#   occurances of each violation    Q:5  
def  violations_vehicle(traffic_dict):
    violations={}
    for d in traffic_dict:
     violation_type=d['violations']
     if violation_type=="[None]":
       continue
    
     if violation_type in violations:
        violations[violation_type]+=1
     else:
        violations[violation_type]=1
    return violations
violation_type_counts= violations_vehicle(traffic_dict)       
print("violations with no. of occurances is:",violation_type_counts)
#  safety   index per each zone   Q:6
def safety_indexs(traffic_dict):
    zones_data = {}
    
    for d in traffic_dict:
        zone = d['zone']
        status = d['status']
        
        if zone not in zones_data:
            zones_data[zone] = {'total': 0, 'smooth': 0}
        
        zones_data[zone]['total'] += 1
        if status == "Smooth":
            zones_data[zone]['smooth'] += 1
    
    
    safety_index = {}
    for zone, data in zones_data.items():
        total = data['total']
        smooth = data['smooth']
        safety = (smooth / total) * 100  
        safety_index[zone] = round(safety, 2)
    
    return safety_index


safety = safety_indexs(traffic_dict)
print("Safety index per zone:", safety)


         
#vehicle_summary_category   Q:7
def vehicle_summary_category(traffic_dict):

    summary = {}  

    for d in traffic_dict:
        vehicle = d['vehicle']
        speed = int(d['speed'])
        status = d['status']

       
        if vehicle not in summary:
            summary[vehicle] = {
                "count": 0,
                "total_speed": 0,
                "smooth": 0,
                "busy": 0,
                "congested": 0
            }

        summary[vehicle]["count"] += 1

     
        summary[vehicle]["total_speed"] += speed

       
        if status.lower() == "smooth":
            summary[vehicle]["smooth"] += 1
        elif status.lower() == "busy":
            summary[vehicle]["busy"] += 1
        elif status.lower() == "congested":
            summary[vehicle]["congested"] += 1

    
    for vehicle, data in summary.items():
        data["avg_speed"] = data["total_speed"] / data["count"]

    return summary
print("Vehicle Summary by Category:", vehicle_summary_category(traffic_dict))


def high_congestion_zones(traffic_dict):
    zones = {}

    for d in traffic_dict:
        zone = d['zone']
        status = d['status']

        if zone not in zones:
            zones[zone] = 0

        if status.lower() == "congested":
            zones[zone] += 1

    return zones
print("High Congestion Zones:", high_congestion_zones(traffic_dict))

def classify_time_window(traffic_dict):
    result=[]
    for d in traffic_dict:
        time=d['time']
        hour=int(d['time'].split(":")[0])
        
        if 5<hour<12:
            window="morning"
        elif 12<=hour<16:
            window="Afternoon"
        elif 16<=hour<20:
            wiindow="evening"
        else:
            window="night"
            
        result.append((d['id'],time,window))
    return result
print("Time Window Classification:", classify_time_window(traffic_dict))    


        
        
def zone_level_report(traffic_dict):
    zones = {}

    # STEP 1: Data collection for each zone
    for d in traffic_dict:
        zone = d['zone']
        vehicle = d['vehicle']
        speed = int(d['speed'])
        status = d['status'].lower()
        violation = d['violations']
        # Initialize zone data structure
        if zone not in zones:
            zones[zone] = {
                "total": 0,
                "speeds": [],
                "violations": [],
                "vehicles": {},
                "smooth": 0,
                "busy": 0,
                "congested": 0
            }
        # Count total logs
        zones[zone]["total"] += 1

        # Store speed
        zones[zone]["speeds"].append(speed)

        # Store violation
        if violation != "[None]":
            zones[zone]["violations"].append(violation)

        # Count vehicle type
        if vehicle not in zones[zone]["vehicles"]:
          zones[zone]["vehicles"][vehicle] = 1
        else:
          zones[zone]["vehicles"][vehicle] += 1


        # Count safety status
        if status == "smooth":
            zones[zone]["smooth"] += 1
        elif status == "busy":
            zones[zone]["busy"] += 1
        elif status == "congested":
            zones[zone]["congested"] += 1

    # STEP 2: Build final report
    report = {}

    for zone, data in zones.items():

        # Avg speed
        avg_speed = sum(data["speeds"]) / len(data["speeds"])


        # Final zone report
        report[zone] = {
            "Total Vehicles": data["total"],
            "Average Speed": avg_speed,
            "Violations": data["violations"],
            " Vehicles": data["vehicles"],
            "Safety Summary": {
                "Smooth": data["smooth"],
                "Busy": data["busy"],
                "Congested": data["congested"]
            }
        }

    return report


print("reports are", zone_level_report(traffic_dict))
