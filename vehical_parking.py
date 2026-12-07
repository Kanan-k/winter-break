park=50
while True:
 choice=int(input('''What do you wanna do today
                1.vehical entry
                2.vehical exit
                '''))

 if(choice==1):
  if(park>0):
   park=park-1
   print("Vehical parked ")
   print("Number of slots are:",park)
  else:
   print("sorry the slots are full")
 if(choice==2):
  if(park<50):
   park=park+1
   print("Vehical removed")
   print("Number of slots are:",park)
  else:
   print("sorry the slots are empty")
