#Task-A
# get the input date/month/year
date = 0
month = 0
year = 0






def main():

       
    global date,month,year
    # Reset global variables
    date = 0
    month = 0
    year = 0
    # Get the input from the user for the date
    while True:
        try:
            
            input_date = int(input("Please enter the day of the survey in the format DD: "))


            # Check if the value is within the valid range
            if 1 <= input_date <= 31 :
                date = input_date
                
                break

            else:
                print("Out of range - values must be in the range 1 and 31.")


             
        
        except ValueError:
            print("Integer required.")

    
    
    #Get the input from user for the Month
    while True:
        try:
            
            input_month = int(input("Please enter the month of the survey in the format MM:"))


        
            #Check the range
            if 1 <= input_month <= 12 :
                month = input_month
                
                break

            else:
                print("Out of range - values must be in the range 1 and 12.")


  
        except ValueError:
                print("Integer required")

        


    
    #Get the input from user for year
    while True:
        try:
            
            input_year = int(input("Please enter the year of the survey in the format YYYY:"))


            #Check the range
            if 2000 <= input_year <= 2024 :
                year = input_year
                
                break

            else:    
                print("Out of range - values must range from 2000 and 2024.")



        except ValueError:
            print("Integer required")

    
    
#Task-B


    
    import csv

    
    # Check whether this is the date user wanted 
    if date == 15 and month == 6 and year == 2024 :

        #the name of the selected file:

        print("*************************** ")
        
        print("data file selected is traffic_data15062024.csv")

        print("*************************** ")


        #open the csv file for reading
        with open('traffic_data15062024.csv', 'r') as file :

            total_vehicles = 0
            number_of_trucks = 0
            number_of_electirc_vehicles = 0
            number_of_two_wheelers = 0
            busses_leaving_ElmAvenue = 0
            without_turning = 0
            total_bicycle = 0
            over_speed = 0
            only_elm_avenue = 0
            only_hanly_high_way = 0
            elm_avenue_scooter = 0
            hourly_vehicle_count = {}
            rain_hours = {}

            


            reader = csv.reader(file) #it's create each row to a list
            next(reader)   # Skip the header

        
            for row in reader :
                
                # The total number of vehicles passing through all junctions for the selected date.
                if len(row) >= 9 and row[8] :   

                    total_vehicles += 1




                # The total number of trucks passing through all junctions for the selected date.
                if len(row) >= 9 and row[8] == "Truck" :  
                        
                    number_of_trucks += 1




                #The total number of electric vehicles passing through all junctions for the selected date
                if len(row) >= 9 and row[9] == "True" :  

                    number_of_electirc_vehicles += 1




                # The number of “two wheeled” vehicles through all junctions for the date
                if len(row) >= 9 and row[8] in ("Bicycle", "Scooter", "Motorcycle") :  

                    number_of_two_wheelers += 1



                # The total number of busses leaving Elm Avenue/Rabbit Road junction heading north
                if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road" and row[4] == "N" and row[8] == "Buss" : 

                    busses_leaving_ElmAvenue += 1 





                # The total number of vehicles passing through both junctions without turning left or right
                if len(row) >= 9 and row[3] == row[4] : 

                    without_turning += 1



                # The average number Bicycles per hour for the selected date 
                if len(row) >= 9 and row[8] == "Bicycle" :

                    total_bicycle += 1
                


                # The total number of vehicles recorded as over the speed limit for the selected date
                if len(row) >= 9 and int(row[6]) < int(row[7]) :
                    
                    over_speed += 1



                # The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date
                if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road" :

                    only_elm_avenue += 1


                # The total number of vehicles recorded through only Hanley Highway/Westway junction for the selected date
                if len(row) >= 9 and row[0] == "Hanley Highway/Westway" :

                    only_hanly_high_way += 1



                # The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters
                if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road" and row[8] == "Scooter" :

                    elm_avenue_scooter += 1

                    

                # The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway
                if len(row) >= 9 and row[0] == "Hanley Highway/Westway" :

                    time = row[2]
                    hour = time.split(':')[0]


                    if hour not in hourly_vehicle_count :

                        hourly_vehicle_count[hour] = 1

                    else:

                        hourly_vehicle_count[hour] += 1




                # The total number of hours of rain on the selected date
                if len(row) >= 9 and (row[5] == "Light Rain" or row[5] == "Heavy Rain") :

                    time = row[2]
                    hour = time.split(':')[0]  
                    
                    if hour not in rain_hours:

                        rain_hours[hour] = 1

                    else:   

                        rain_hours[hour] += 1
                    

            # The percentage of all vehicles recorded that are Trucks for the selected date
            percentage_of_truck = round((number_of_trucks/total_vehicles)*100)


            # The average number Bicycles per hour for the selected date
            average_bicycles_per_hour = round(total_bicycle/24)


            # The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters
            percentage_of_elm_avenue_scooter = round(int((elm_avenue_scooter / only_elm_avenue)*100))

            

            #The highest number of vehicles in an hour on Hanley Highway/Westway
            peak_hour = max(hourly_vehicle_count, key=hourly_vehicle_count.get)
            vehicle_count_in_peak_hour = hourly_vehicle_count[peak_hour]

            # The total number of hours of rain on the selected date
            overcast_hours = [hour for hour, count in rain_hours.items() if count > 0]



            #Print the output values to idle shell
            print(f"The total number of vehicles recorded for this date is {total_vehicles}")
            print(f"The total number of trucks recorded for this date is {number_of_trucks}")
            print(f"The total number of electric vehicles for this date is {number_of_electirc_vehicles}")
            print(f"The total number of two-wheeled vehicles for this date is {number_of_two_wheelers}")
            print(f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {busses_leaving_ElmAvenue}")
            print(f"The total number of Vehicles through both junctions not turning left or right is {without_turning}")
            print(f"The percentage of total vehicles recorded that are trucks for this date is {percentage_of_truck} %")
            print(f"The average number of Bikes per hour for this date is {average_bicycles_per_hour}")

            print(f"\nThe total number of Vehicles recorded as over the speed limit for this date is {over_speed}")
            print(f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {only_elm_avenue}")
            print(f"The total number of vehicles recorded through Hanley Highway/Westway junction is {only_hanly_high_way}")
            print(f"{percentage_of_elm_avenue_scooter}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.")
            
            print(f"\nThe highest number of vehicles in an hour on Hanley Highway/Westway is {vehicle_count_in_peak_hour}")
            print(f"The most vehicles through Hanley Highway/Westway were recorded between {peak_hour}:00 and {int(peak_hour) + 1}:00")
            print(f"The number of hours of rain for this date is {len(overcast_hours)}")
           


            #Task-c
            #The program should collect the “outcomes” (part B) results and add them to a list. It should then save the list as a text file with the filename “results.txt”.


            # Collect outcomes into a list
            outcomes = [
                f"data file selected is traffic_data15062024.csv",
                f"The total number of vehicles recorded for this date is {total_vehicles}",
                f"The total number of trucks recorded for this date is {number_of_trucks}",
                f"The total number of electric vehicles for this date is  {number_of_electirc_vehicles}",
                f"The total number of two-wheeled vehicles for this date is  {number_of_two_wheelers}",
                f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {busses_leaving_ElmAvenue}",
                f"The total number of Vehicles through both junctions not turning left or right is {without_turning}",
                f"The percentage of total vehicles recorded that are trucks for this date is {percentage_of_truck}%",
                f"the average number of Bikes per hour for this date is {average_bicycles_per_hour}",
                f"The total number of Vehicles recorded as over the speed limit for this date is {over_speed}",
                f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {only_elm_avenue}",
                f"The total number of vehicles recorded through Hanley Highway/Westway junction is {only_hanly_high_way}",
                f"{percentage_of_elm_avenue_scooter}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters",
                f"The highest number of vehicles in an hour on Hanley Highway/Westway is {vehicle_count_in_peak_hour}",
                f"The most vehicles through Hanley Highway/Westway were recorded between {peak_hour}:00 and {int(peak_hour) + 1}:00",
                f"The number of hours of rain for this date is {len(overcast_hours)}",
                f"\n***************************\n"]


            #save the list as a text file with the filename “results.txt”
            with open("results.txt", "a") as file :

                for outcome in outcomes:
                    file.write(outcome + "\n")


           




    # Check whether this is the date user wanted 
    elif date == 16 and month == 6 and year == 2024 :

        #file name
        print("*************************** ")
        
        print("data file selected is traffic_data16062024.csv")

        print("*************************** ")


        #open the csv file for reading
        with open('traffic_data16062024.csv', 'r') as file: 

            number_of_trucks = 0
            total_vehicles = 0
            number_of_electirc_vehicles = 0
            number_of_two_wheelers = 0
            busses_leaving_ElmAvenue = 0
            without_turning = 0
            total_bicycle = 0
            over_speed = 0
            only_elm_avenue = 0
            only_hanly_high_way = 0
            elm_avenue_scooter = 0
            hourly_vehicle_count = {}
            rain_hours = {}
            
            

            reader = csv.reader(file) #it's create each row to a list
            next(reader)   # Skip the header

        
            for row in reader :
                # The total number of vehicles passing through all junctions for the selected date. 
                if len(row) >= 9 and row[8] :   

                    total_vehicles += 1


                # The total number of trucks passing through all junctions for the selected date.
                if len(row) >=9 and row[8] == "Truck" :    

                    number_of_trucks += 1 



                #The total number of electric vehicles passing through all junctions for the selected date
                if len(row) >= 10 and row[9] == "True" :
                    
                    number_of_electirc_vehicles += 1


                # The number of “two wheeled” vehicles through all junctions for the date 
                if len(row) >= 9 and row[8] in ("Bicycle", "Scooter", "Motorcycle"):

                    
                    number_of_two_wheelers += 1


                # The total number of busses leaving Elm Avenue/Rabbit Road junction heading north
                if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road" and row[4] == "N" and row[8] == "Buss" :

                    busses_leaving_ElmAvenue += 1


                # The total number of vehicles passing through both junctions without turning left or right
                if len(row) >= 9 and row[3] == row[4] : 

                    without_turning += 1
                



                # The average number Bicycles per hour for the selected date
                if len(row) >= 9 and row[8] == "Bicycle" :

                    total_bicycle += 1





                # The total number of vehicles recorded as over the speed limit for the selected date
                if len(row) >= 9 and int(row[6]) < int(row[7]) :


                    over_speed += 1


                # The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date
                if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road" :

                    only_elm_avenue += 1


                    
                # The total number of vehicles recorded through only Hanley Highway/Westway junction for the selected date
                if len(row) >= 9 and row[0] == "Hanley Highway/Westway" :

                    only_hanly_high_way += 1



                # The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters
                if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road" and row[8] == "Scooter" :

                    elm_avenue_scooter += 1

                




                # The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway
                if len(row) >= 9 and row[0] == "Hanley Highway/Westway" :

                    time = row[2]
                    hour = time.split(':')[0]

                    if hour not in hourly_vehicle_count:

                        hourly_vehicle_count[hour] = 1

                    else:

                        hourly_vehicle_count[hour] += 1


                # The total number of hours of rain on the selected date
                if len(row) >= 9 and (row[5] == "Light Rain" or row[5] == "Heavy Rain") :

                    time = row[2]
                    hour = time.split(':')[0]  
                        
                    if hour not in rain_hours:

                        rain_hours[hour] = 0       

                    else:

                        rain_hours[hour] += 1


            # The percentage of all vehicles recorded that are Trucks for the selected date
            percentage_of_truck = round((number_of_trucks/total_vehicles)*100)


            # The average number Bicycles per hour for the selected date
            average_bicycles_per_hour = round(total_bicycle/24)
            

            # The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters
            percentage_of_elm_avenue_scooter = round(int((elm_avenue_scooter/only_elm_avenue)*100))

            #The highest number of vehicles in an hour on Hanley Highway/Westway
            peak_hour = max(hourly_vehicle_count, key=hourly_vehicle_count.get)
            vehicle_count_in_peak_hour = hourly_vehicle_count[peak_hour]
        
                    
            # The total number of hours of rain on the selected date
            overcast_hours = [hour for hour, count in rain_hours.items() if count > 0]


 



            #Print the output values to idle shell
            print(f"data file selected is traffic_data16062024.csv")
            print(f"The total number of trucks recorded for this date is {number_of_trucks}")
            print(f"The total number of electric vehicles for this date is {number_of_electirc_vehicles}")
            print(f"The total number of two-wheeled vehicles for this date is {number_of_two_wheelers}")
            print(f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {busses_leaving_ElmAvenue}")
            print(f"The total number of Vehicles through both junctions not turning left or right is {without_turning}")
            print(f"The percentage of total vehicles recorded that are trucks for this date is {percentage_of_truck} %")
            print(f"The average number of Bikes per hour for this date is {average_bicycles_per_hour}")

            print(f"\nThe total number of Vehicles recorded as over the speed limit for this date is {over_speed}")
            print(f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {only_elm_avenue}")
            print(f"The total number of vehicles recorded through Hanley Highway/Westway junction is {only_hanly_high_way}")
            print(f"{percentage_of_elm_avenue_scooter}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.")
            
            print(f"\nThe highest number of vehicles in an hour on Hanley Highway/Westway is {vehicle_count_in_peak_hour}")
            print(f"The most vehicles through Hanley Highway/Westway were recorded between {peak_hour}:00 and {int(peak_hour) + 1}:00")
            print(f"The number of hours of rain for this date is {len(overcast_hours)}")
 

            #Task-C
            #The program should collect the “outcomes” (part B) results and add them to a list. It should then save the list as a text file with the filename “results.txt”.

            
            # Collect outcomes into a list
            outcomes = [
                f"data file selected is traffic_data16062024.csv",
                f"The total number of vehicles recorded for this date is {total_vehicles}",
                f"The total number of trucks recorded for this date is {number_of_trucks}",
                f"The total number of electric vehicles for this date is  {number_of_electirc_vehicles}",
                f"The total number of two-wheeled vehicles for this date is  {number_of_two_wheelers}",
                f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {busses_leaving_ElmAvenue}",
                f"TThe total number of Vehicles through both junctions not turning left or right is {without_turning}",
                f"The percentage of total vehicles recorded that are trucks for this date is {percentage_of_truck}%",
                f"the average number of Bikes per hour for this date is {average_bicycles_per_hour}",
                f"The total number of Vehicles recorded as over the speed limit for this date is {over_speed}",
                f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {only_elm_avenue}",
                f"The total number of vehicles recorded through Hanley Highway/Westway junction is {only_hanly_high_way}",
                f"{percentage_of_elm_avenue_scooter}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters",
                f"The highest number of vehicles in an hour on Hanley Highway/Westway is {vehicle_count_in_peak_hour}",
                f"The most vehicles through Hanley Highway/Westway were recorded between {peak_hour}:00 and {int(peak_hour) + 1}:00",
                f"The number of hours of rain for this date is {len(overcast_hours)}",
                f"\n***************************\n"]
             
            #save the list as a text file with the filename “results.txt”
            with open("results.txt", "a") as file :

                for outcome in outcomes:
                    file.write(outcome + "\n")



            

    else:
        # Check whether this is the date user wanted 
        if date == 21 and month == 6 and year == 2024 :

            #file name
            print("*************************** ")
            
            print("data file selected is traffic_data21062024.csv")

            print("*************************** ")


            #open the csv file for reading
            with open('traffic_data21062024.csv', 'r') as file : 
                
                total_vehicles = 0
                number_of_trucks = 0
                number_of_electirc_vehicles = 0
                number_of_two_wheelers = 0
                busses_leaving_ElmAvenue = 0
                without_turning = 0
                total_bicycle = 0
                over_speed = 0
                only_elm_avenue = 0
                only_hanly_high_way = 0
                elm_avenue_scooter = 0
                hourly_vehicle_count = {}
                rain_hours = {}
                
                
                

                
                reader = csv.reader(file) #it's create each row to a list
                next(reader)   # Skip the header

            
                for row in reader :
                    # The total number of vehicles passing through all junctions for the selected date. 
                    if len(row) >= 9 and row[8] : 

                        total_vehicles += 1







                    # The total number of trucks passing through all junctions for the selected date. 
                    if len(row) >= 9 and row[8] == "Truck" :  

                        number_of_trucks += 1







                    #The total number of electric vehicles passing through all junctions for the selected date
                    if len(row) >= 10 and row[9] == "True" :  
                    
                        number_of_electirc_vehicles += 1







                    # The number of “two wheeled” vehicles through all junctions for the date 
                    if len(row) >= 9 and row[8] in ("Bicycle", "Scooter", "Motorcycle") :  

                        number_of_two_wheelers += 1







                    # The total number of busses leaving Elm Avenue/Rabbit Road junction heading north
                    if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road" and row[4] == "N" and row[8] == "Buss" : 

                        busses_leaving_ElmAvenue += 1






                    # The total number of vehicles passing through both junctions without turning left or right
                    if len(row) >= 9 and row[3] == row[4] : 

                        without_turning += 1






                    # The average number Bicycles per hour for the selected date 
                    if len(row) >= 9 and row[8] == "Bicycle" : 
                        
                        total_bicycle += 1

                    







                    # The total number of vehicles recorded as over the speed limit for the selected date
                    if len(row) >= 9 and int(row[6]) < int(row[7]) :

                        over_speed += 1

                        
                            
                    # The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date
                    if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road" :

                        only_elm_avenue += 1
    

                        
                    # The total number of vehicles recorded through only Hanley Highway/Westway junction for the selected date
                    if len(row) >= 9 and row[0] == "Hanley Highway/Westway" :

                        only_hanly_high_way += 1
                            


                    # The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters
                    if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road" and row[8] == "Scooter" :

                        elm_avenue_scooter += 1

                    

                    # The total number of hours of rain on the selected date
                    if len(row) >= 9 and (row[5] == "Light Rain" or row[5] == "Heavy Rain") :

                        time = row[2]
                        hour = time.split(':')[0]  
                        
                        if hour not in rain_hours:
                            
                            rain_hours[hour] = 0

                        else:
                                
                            rain_hours[hour] += 1





                    # The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway
                    if len(row) >= 9 and row[0] == "Hanley Highway/Westway" :

                        time = row[2]
                        hour = time.split(':')[0]

                        if hour not in hourly_vehicle_count:

                            hourly_vehicle_count[hour] = 1

                        else:

                            hourly_vehicle_count[hour] += 1


                # The percentage of all vehicles recorded that are Trucks for the selected date
                percentage_of_truck = round((number_of_trucks/total_vehicles)*100)    


                # The average number Bicycles per hour for the selected date 
                average_bicycles_per_hour = round(total_bicycle/24)



                #The highest number of vehicles in an hour on Hanley Highway/Westway
                peak_hour = max(hourly_vehicle_count, key=hourly_vehicle_count.get)
                vehicle_count_in_peak_hour = hourly_vehicle_count[peak_hour]
                    



                # The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters
                percentage_of_elm_avenue_scooter = round(int((elm_avenue_scooter/only_elm_avenue)*100))
                


                # The total number of hours of rain on the selected date
                overcast_hours = [hour for hour, count in rain_hours.items() if count > 0]

                
                    
                        
                #Print the output values to idle shell
                print(f"The total number of vehicles recorded for this date is {total_vehicles}")
                print(f"The total number of trucks recorded for this date is {number_of_trucks}")
                print(f"The total number of electric vehicles for this date is {number_of_electirc_vehicles}")
                print(f"The total number of two-wheeled vehicles for this date is {number_of_two_wheelers}")
                print(f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {busses_leaving_ElmAvenue}")
                print(f"The total number of Vehicles through both junctions not turning left or right is {without_turning}")
                print(f"The percentage of total vehicles recorded that are trucks for this date is {percentage_of_truck} %")
                print(f"The average number of Bikes per hour for this date is {average_bicycles_per_hour}")

                print(f"\nThe total number of Vehicles recorded as over the speed limit for this date is {over_speed}")
                print(f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {only_elm_avenue}")
                print(f"The total number of vehicles recorded through Hanley Highway/Westway junction is {only_hanly_high_way}")
                print(f"{percentage_of_elm_avenue_scooter}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.")
                
                print(f"\nThe highest number of vehicles in an hour on Hanley Highway/Westway is {vehicle_count_in_peak_hour}")
                print(f"The most vehicles through Hanley Highway/Westway were recorded between {peak_hour}:00 and {int(peak_hour) + 1}:00")
                print(f"The number of hours of rain for this date is {len(overcast_hours)}")

                #Task-C
                #The program should collect the “outcomes” (part B) results and add them to a list. It should then save the list as a text file with the filename “results.txt”.


                # Collect outcomes into a list
                outcomes = [
                    f"data file selected is traffic_data21062024.csv",
                    f"The total number of vehicles recorded for this date is {total_vehicles}",
                    f"The total number of trucks recorded for this date is {number_of_trucks}",
                    f"The total number of electric vehicles for this date is  {number_of_electirc_vehicles}",
                    f"The total number of two-wheeled vehicles for this date is  {number_of_two_wheelers}",
                    f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {busses_leaving_ElmAvenue}",
                    f"TThe total number of Vehicles through both junctions not turning left or right is {without_turning}",
                    f"The percentage of total vehicles recorded that are trucks for this date is {percentage_of_truck}%",
                    f"the average number of Bikes per hour for this date is {average_bicycles_per_hour}",
                    f"The total number of Vehicles recorded as over the speed limit for this date is {over_speed}",
                    f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {only_elm_avenue}",
                    f"The total number of vehicles recorded through Hanley Highway/Westway junction is {only_hanly_high_way}",
                    f"{percentage_of_elm_avenue_scooter}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.",
                    f"\nThe highest number of vehicles in an hour on Hanley Highway/Westway is {vehicle_count_in_peak_hour}",
                    f"The most vehicles through Hanley Highway/Westway were recorded between {peak_hour}:00 and {int(peak_hour) + 1}:00",
                    f"The number of hours of rain for this date is {len(overcast_hours)}",
                    f"\n***************************\n"]

                #save the list as a text file with the filename “results.txt”
                with open("results.txt", "a") as file :

                    for outcome in outcomes:
                        file.write(outcome + "\n")

                




            






            

            



main()

