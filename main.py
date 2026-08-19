import keyword
name= input ("enter name:")
goal= input ("input your goal:")
month=input ("enter month :")
dailyMinutes= 30

print ("\nname:",name)
print ("goal:",goal)
print ("month:",month)
print ("daily practice:",dailyMinutes,"minutes")

print ("\nmy personal goal plan\n")
print ("goal status:", end=" ")
print ("not started")
print ("not started")
print ("not started")
print ("progress reminder:", end= " - ")
print ("prctice everyday")
print (name,"plans to work on",goal,"for",dailyMinutes,"minutes everyday")
print ("\npython keywords are...")
print (keyword.kwlist)