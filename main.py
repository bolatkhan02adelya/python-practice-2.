# D1
customer_name = (str(input()))
subtotal = 0
count = 0
while True :
     item_name = (str(input()))

     if item_name=="done":
          break
     count += 1
     price = (float(input()))
     subtotal += price

print("Customer : " , customer_name )
print("Items : " , count)
print("Subtotal : " , subtotal , "KZT")



#D2
current_hour =(int(input()))
subtotal = (float(input()))
discount = 0
if 6 <= current_hour < 12 :
    discount = subtotal * 0.1
    print("Time period : Morning discount")
elif 12 <= current_hour < 17 :
    print("Time period : No discount")
elif 17 <= current_hour < 22 :
    discount = subtotal * 0.05
    print("Time period : Evening discount")
else:
    print("Time period : Closed")
    exit()

tip = ( subtotal - discount ) * 0.10
total = subtotal - discount + tip


print("Discount : " , discount , "KZT")
print("Tip (10%) : " , tip , "KZT")
print("Total : " , total , "KZT")



#D3
name  = (str(input()))

print("Name uppercase : " , name.upper())
print("Name lowercase : " , name.lower())
print("Name length : " , len(name))
if name[0].upper() == 'A' or name[0].upper() == 'S' :
     print("Vip customer")
else :
    print("Regular customer")






