# calcualtipr gn
customer_name=input('enter your name ')
pen_price=10
folder_price=25
notebook_price=40
quantity_of_pen=int(input('enter quantity of pen:'))
quantity_of_folder=int(input('enter quantity of folder'))
quantity_of_notebook=int(input('enter quantity of notebook:'))
if quantity_of_pen < 0 or quantity_of_folder < 0 or quantity_of_notebook< 0: 
    print('invalid quantity')
else:
    print('quantites are valid')   

    pensub_total=(pen_price*quantity_of_pen)
    foldersubtotal=(folder_price*quantity_of_folder)
    notebooksubtotal=(notebook_price*quantity_of_notebook)
    print('customer name :',customer_name)
    
    print('pensubtotal:', pensub_total)
    print('foldersubtotal:',foldersubtotal)
    print('notebooksubtotal:',notebooksubtotal)
    total=(pensub_total + foldersubtotal + notebooksubtotal )


    if total >=500:  
        print(' you are eligable for Free delivery:if you want')
    else:
        print("Delivery charges apply 50 rs")

    delivery = input("Do you want home delivery? yes/no: ") .lower().strip()   

    if delivery == "yes":
        customer_address = input("Enter your address: ")
        print("Delivery address:", customer_address)
        if total <500:
         total=total+50
         
    extra_instructions=input('do you want to gave extra instructions to delivery guy regarding order delivery? yes/no:') .lower().strip()   
    if extra_instructions =='yes':
     delivery_instructions=input('enter instructions please:')
     print('instructions for delivery guy:',delivery_instructions)
     print('thankyou for purchasing from us  ')
    else:
     print("Customer will collect the order.")

    print("Total price:", total)

    print('thank you for purchasing from us ')

