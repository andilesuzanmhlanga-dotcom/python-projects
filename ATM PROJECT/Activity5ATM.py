insert_card = input("insert your card (press Enter when ready): ")
pin = input("enter your pin:")

correct_pin = "12345"
if pin == correct_pin:
    print("logging in")
else:
    print("wrong pin") 

cardless_service = input("Press to start cardless service: ")

if insert_card:
    option = "card"
elif cardless_service:
    option = "cardless"
else:
    option = None  
  
def press():
    press_option = input("Choose an option (withdraw/ deposit/ balance): ")
    print("You chose:", press_option)
if option is not None:
    print("You selected:", option)
    press()
else:
    print("No option selected. Try again")



