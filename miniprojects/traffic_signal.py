
import time

roads = ["North", "East", "South", "West"]

Normal_Time = 5
Emergency_Time = 3

while True:
    print("\n++++++ TRAFFIC SIGNAL SYSTEM ++++++")
    print("1. NORMAL TRAFFIC")
    print("2. AMBULANCE EMERGENCY")
    print("3. EXIT")

    choice = input("ENTER YOUR CHOICE: ")

    if choice == "1":
        for road in roads:
            print("\nGREEN:", road)

            for other_road in roads:
                if other_road != road:
                    print("RED:", other_road)
            time.sleep(Normal_Time)

            print("\nYELLOW:", road)
            time.sleep(4)
            print("\nRED:", road)
            time.sleep(2)

    elif choice == "2":
        ambulance_road = input(
            "ENTER AMBULANCE ROAD (North/East/South/West): "
        ).strip().title()

        if ambulance_road not in roads:
            print("INVALID CHOICE!! TRY AGAIN")
            continue

        print("\nAMBULANCE DETECTED ON:", ambulance_road)

       
        print("\nGREEN:", ambulance_road)

        for road in roads:
            if road != ambulance_road:
                print("RED:", road)
        time.sleep(5)

        print("\nYELLOW:", ambulance_road)
        time.sleep(4)
      
        print("\nRED:", ambulance_road)
        time.sleep(2)
        
        print("\n+++++ ALL SIGNALS RED +++++")
        
        for road in roads:
            print("RED:", road)

        time.sleep(Emergency_Time)

        print("\nEMERGENCY PHASE COMPLETED <3")

    elif choice == "3":
        print("++++++ TRAFFIC SYSTEM STOPPED ++++++.")
        break

    else:
        print("INVALID CHOICE!!")
        print("CHOICE MUST BE 1, 2 OR 3!")
