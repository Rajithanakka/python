import time
import threading

def clg1(kkd):
    print("clg1 in kkd")
    for clg1 in kkd:
        time.sleep(0.2)
        print(clg1)

def clg2(rajmundry):
    print("clg2 in rajmundry")
    for clg2 in rajmundry:
        time.sleep(0.2)
        print(clg2)

def clg3(samalkota):
    print("clg3in samalkota")
    for clg3 in samalkota:
        time.sleep(0.2)
        print(clg3)

x=["aditya college","Narayana college","PR college","vijay gayatri college"]
y=["pragati college","prakash college","giet college","jntuk college"]
z=["andhra colleg","nannaya college","kl college","osmania college"]

t1=threading.Thread(target=clg1,args=(x,))
t2=threading.Thread(target=clg2,args=(y,))
t3=threading.Thread(target=clg3,args=(z,))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()
