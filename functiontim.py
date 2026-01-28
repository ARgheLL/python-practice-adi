import time
def counter(end , start=0):      #in function defining parameter beffore hand can help set default parameters like start=0
    for i in range(start,end+1):
        print(i)
        time.sleep(1)
    print("DONE")

counter(10)


def phn_num(country,area,number):
    return f"{country}-{area}-{number}"    
my_phn=phn_num(country=91,area=21,number=8767435397)    # here u have added country = and this makes it like a keyword in function
print(my_phn)