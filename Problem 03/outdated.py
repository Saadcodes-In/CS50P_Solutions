def main():

    Out_dated()

def Out_dated():
            
            # A list of months 
            month = [
                        "January",
                        "February",
                        "March",
                        "April",
                        "May",
                        "June",
                        "July",
                        "August",
                        "September",
                        "October",
                        "November",
                        "December"
                    ]
            
            while True:

                try:

                    date = input("Date:")

                    if "/" in date:
                        # Spliting month day and year
                        month,day,year = date.split("/")
                        # Convering strings into integers
                        month = int(month)
                        day = int(day)

                        # Validating the month and day
                        if 0 < month <= 12 and 0 < day <= 31:
                              
                              print(f"{year}-{month:02}-{day:02}")
                              break
                    else:
                        #   Spliting the str and rest
                          month_str , rest = date.split(" ")
                        #   Separating day and year
                          day,year = rest.replace(","," ").split()
                          day = int(day)

                          if month_str in month and 0 < day <= 31:
                                # Using index to get the month value
                                m = month.index(month_str)+1

                                print(f"{year}-{m:02}-{day:02}")
                                break
                                
                except:
                  
                  continue
            
           
    
main()
