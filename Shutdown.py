def shutdown():
    user = input("Do you want to shutdown?  ")
    if user == "yes":
        print("Shut down")
    elif user == "no":
        print("Cancel")    
    else :
        print("Sorry")  
shutdown()        
