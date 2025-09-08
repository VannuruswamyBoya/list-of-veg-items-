veg = ['tomato','carrot','potato','cucumber']
qty = [10,20,30,40]
price = [25,54,60,68]
while True:
    item = input('which veg you want: ')
    if item in veg:
        q=float(input('How much quantity want: '))
        idx=veg.index(item)
        if q<=qty[idx]:
            qty[idx] = qty[idx]-q
            amount=q*price[idx]
            print(amount)
        else:
             print(item,'we dont have that much ',qty,'kgs of',item)
    else:
        print(item,'is not available')
    user=input('do you want to continue purchasing vagitables: yes/no ')
    if user=='no':
         for i in zip(veg,qty):
             print(i)
         print('closing shop')
         break
        
               
                
